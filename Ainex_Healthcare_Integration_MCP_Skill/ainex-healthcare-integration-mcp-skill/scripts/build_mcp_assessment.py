import json, re, sys
from pathlib import Path

src=Path(sys.argv[1])
data=json.loads(src.read_text(encoding='utf-8'))
unknown=lambda v: v in (None,'','unknown',[],{})
read_only=str(data.get('access_mode','read-only')).lower()=='read-only'

risks=[]
def risk(x):
    if x not in risks: risks.append(x)
if str(data.get('transport','')).lower() not in ('streamable http','streamable-http','streamable'):
    risk('The configured MCP transport is not recorded as Streamable HTTP. Reconfirm compatibility with current Copilot Studio documentation.')
if unknown(data.get('mcp_server_url')): risk('MCP server URL is not recorded.')
if unknown(data.get('client_authentication')): risk('MCP client-to-server authentication is not recorded.')
if unknown(data.get('backend_authentication')): risk('MCP server-to-backend authentication is not recorded.')
if unknown(data.get('patient_context')): risk('Patient-context validation is not recorded.')
if not data.get('resource_allowlist'): risk('FHIR resource allowlist is empty.')
if unknown(data.get('cache_and_retention')): risk('Cache and retention rules are not recorded.')
if not read_only:
    risk('Write capability is requested. Require explicit approval, validation, idempotency, concurrency, provenance, audit and rollback/compensation.')
if data.get('influences_individual_care') in (True,'yes'):
    risk('The tools may influence individual care. Obtain accountable clinical-safety applicability review and define human oversight.')
for k,label in [('named_sponsor','Accountable sponsor'),('service_owner','Service owner'),('dpo_or_ig_lead','DPO/IG lead'),('security_lead','Security lead')]:
    if unknown(data.get(k)): risk(f'{label} is not recorded.')

# Generate governed tool contracts from intake
resource_allow=set(data.get('resource_allowlist',[]))
field_allow=data.get('field_allowlist',{})
search_allow=data.get('search_parameter_allowlist',{})
tools=[]
unsafe_names=[]
for raw in data.get('tools',[]):
    name=raw.get('name','').strip()
    if not re.fullmatch(r'[a-z][a-z0-9_]{2,63}',name):
        unsafe_names.append(name or '<missing>')
    if name in ('query_fhir','execute_request','run_url','get_any_resource'):
        unsafe_names.append(name)
    resources=raw.get('resources',[])
    outside=[r for r in resources if r not in resource_allow]
    if outside: risk(f"Tool {name or '<missing>'} references resources outside the allowlist: {', '.join(outside)}")
    write=raw.get('access','read').lower()!='read'
    if write and not raw.get('human_approval_required',False):
        risk(f"Write-capable tool {name or '<missing>'} does not require human approval.")
    tools.append({
      'name':name,
      'description':raw.get('description','Evidence required'),
      'owner':raw.get('owner','Unassigned'),
      'backend':raw.get('backend','Unknown'),
      'resources':resources,
      'interactions':raw.get('interactions',['read','search']),
      'access':raw.get('access','read'),
      'human_approval_required':raw.get('human_approval_required',False),
      'patient_context_required':raw.get('patient_context_required',True),
      'input_schema':raw.get('input_schema',{}),
      'output_schema':raw.get('output_schema',{}),
      'field_allowlist':{r:field_allow.get(r,[]) for r in resources},
      'search_parameter_allowlist':{r:search_allow.get(r,[]) for r in resources},
      'max_results':min(int(raw.get('max_results',data.get('max_results',50))),int(data.get('max_results',50))),
      'audit_event':'healthcare_mcp_tool_invocation',
      'status':'Draft for review'
    })
if unsafe_names:
    risk('Unsafe or invalid tool names detected: '+', '.join(sorted(set(unsafe_names))))
if not tools: risk('No MCP tools are defined.')

# Evidence register
evidence=[]
def add(domain,item,owner,required):
    evidence.append({'domain':domain,'item':item,'owner':owner or 'Unassigned','evidence_required':required,'status':'Gap'})
add('Scope','Approved intended use and prohibited use',data.get('named_sponsor'),'Signed scope, users, patient population, excluded uses and success measures')
add('MCP protocol','Server compatibility and transport',data.get('service_owner'),'Server URL, Streamable HTTP behaviour, initialise, tools/list and tools/call evidence')
add('Tool governance','Approved tool catalogue',data.get('service_owner'),'Names, descriptions, schemas, owners, risk, allowed agents and enabled/disabled decision')
add('FHIR conformance','Backend CapabilityStatement review',data.get('service_owner'),'Version, resources, interactions, search parameters, profiles and limits per backend')
add('Identity','Client and backend authentication',data.get('security_lead'),'Authentication flows, registrations, audiences, scopes, secret/certificate handling and rotation')
add('Patient context','Patient and encounter validation',data.get('clinical_owner_or_cso'),'Context source, matching, wrong-patient controls, escalation and audit')
add('Data governance','Minimisation, cache and retention',data.get('dpo_or_ig_lead'),'Allowed fields, purposes, telemetry, regions, cache, retention and deletion')
add('Safety','Clinical-safety applicability and human oversight',data.get('clinical_owner_or_cso'),'Dated applicability decision, approval controls and safety artefacts where required')
add('Testing','Protocol, security, FHIR and orchestration tests',data.get('service_owner'),'Test evidence, acceptance thresholds and regression ownership')
add('Operations','Monitoring, incident, release and rollback',data.get('service_owner'),'KPIs, alerts, support, supplier changes, versioning and rollback evidence')

out={
 'solution':data.get('solution_name','Healthcare Integration MCP Server'),
 'status':'Draft for accountable review',
 'mcp_client':data.get('mcp_client'),
 'transport':data.get('transport'),
 'access_mode':data.get('access_mode'),
 'backends':data.get('backends',[]),
 'tools':tools,
 'resources':data.get('resources',[]),
 'risks_and_gaps':risks,
 'evidence_register':evidence,
 'production_readiness':'Not assessed',
 'disclaimer':'Architecture and implementation preparation only; not live EPR access, MCP registration, clinical-safety sign-off or production authorisation.'
}
Path('healthcare-mcp-assessment.json').write_text(json.dumps(out,indent=2),encoding='utf-8')

lines=[f"# Healthcare MCP Assessment: {out['solution']}",'',f"**Status:** {out['status']}",f"**Client:** {out['mcp_client']}",f"**Transport:** {out['transport']}",f"**Access mode:** {out['access_mode']}",'',f"> {out['disclaimer']}",'','## Risks and gaps']
lines += [f'- {r}' for r in risks] or ['- No automated flags. Accountable review remains required.']
lines += ['','## Governed tool catalogue','','| Tool | Backend | Resources | Access | Patient context | Approval |','|---|---|---|---|---|---|']
for t in tools:
    lines.append(f"| {t['name']} | {t['backend']} | {', '.join(t['resources'])} | {t['access']} | {t['patient_context_required']} | {t['human_approval_required']} |")
lines += ['','## Evidence register','','| Domain | Item | Owner | Evidence required | Status |','|---|---|---|---|---|']
for e in evidence:
    lines.append(f"| {e['domain']} | {e['item']} | {e['owner']} | {e['evidence_required']} | {e['status']} |")
Path('healthcare-mcp-assessment.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

# Generate one file per tool as safe contract metadata
Path('generated-tools').mkdir(exist_ok=True)
for t in tools:
    if t['name']:
        Path('generated-tools',t['name']+'.json').write_text(json.dumps(t,indent=2),encoding='utf-8')
print('Created healthcare-mcp-assessment.json, healthcare-mcp-assessment.md and generated-tools/')
