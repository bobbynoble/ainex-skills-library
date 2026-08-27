# Healthcare MCP Assessment: Ainex Healthcare Integration MCP Server

**Status:** Draft for accountable review
**Client:** Microsoft Copilot Studio
**Transport:** Streamable HTTP
**Access mode:** read-only

> Architecture and implementation preparation only; not live EPR access, MCP registration, clinical-safety sign-off or production authorisation.

## Risks and gaps
- MCP server URL is not recorded.

## Governed tool catalogue

| Tool | Backend | Resources | Access | Patient context | Approval |
|---|---|---|---|---|---|
| get_patient_demographics | Selected approved EPR backend | Patient | read | True | False |
| list_patient_encounters | Selected approved EPR backend | Encounter | read | True | False |
| search_patient_conditions | Selected approved EPR backend | Condition | read | True | False |
| list_patient_documents | Selected approved EPR backend | DocumentReference | read | True | False |
| get_diagnostic_report | Selected approved EPR backend | DiagnosticReport | read | True | False |
| check_epr_connection | Selected approved EPR backend |  | read | False | False |

## Evidence register

| Domain | Item | Owner | Evidence required | Status |
|---|---|---|---|---|
| Scope | Approved intended use and prohibited use | Unassigned | Signed scope, users, patient population, excluded uses and success measures | Gap |
| MCP protocol | Server compatibility and transport | EPR Integration Service Owner | Server URL, Streamable HTTP behaviour, initialise, tools/list and tools/call evidence | Gap |
| Tool governance | Approved tool catalogue | EPR Integration Service Owner | Names, descriptions, schemas, owners, risk, allowed agents and enabled/disabled decision | Gap |
| FHIR conformance | Backend CapabilityStatement review | EPR Integration Service Owner | Version, resources, interactions, search parameters, profiles and limits per backend | Gap |
| Identity | Client and backend authentication | Cyber Security Lead | Authentication flows, registrations, audiences, scopes, secret/certificate handling and rotation | Gap |
| Patient context | Patient and encounter validation | Clinical-safety applicability review required | Context source, matching, wrong-patient controls, escalation and audit | Gap |
| Data governance | Minimisation, cache and retention | DPO / IG Lead | Allowed fields, purposes, telemetry, regions, cache, retention and deletion | Gap |
| Safety | Clinical-safety applicability and human oversight | Clinical-safety applicability review required | Dated applicability decision, approval controls and safety artefacts where required | Gap |
| Testing | Protocol, security, FHIR and orchestration tests | EPR Integration Service Owner | Test evidence, acceptance thresholds and regression ownership | Gap |
| Operations | Monitoring, incident, release and rollback | EPR Integration Service Owner | KPIs, alerts, support, supplier changes, versioning and rollback evidence | Gap |
