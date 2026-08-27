import json, re, sys
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
p=root/'healthcare-mcp-assessment.json'
x=json.loads(p.read_text(encoding='utf-8'))
errors=[]; warnings=[]
names=set()
for t in x.get('tools',[]):
    n=t.get('name','')
    if not re.fullmatch(r'[a-z][a-z0-9_]{2,63}',n): errors.append(f'Invalid tool name: {n}')
    if n in names: errors.append(f'Duplicate tool name: {n}')
    names.add(n)
    if not t.get('description') or t.get('description')=='Evidence required': warnings.append(f'Description needs review: {n}')
    if t.get('access')!='read' and not t.get('human_approval_required'): errors.append(f'Write tool lacks approval: {n}')
    if t.get('patient_context_required') and not t.get('input_schema'): warnings.append(f'Patient-context input schema needs definition: {n}')
print(json.dumps({'valid':not errors,'errors':errors,'warnings':warnings},indent=2))
sys.exit(1 if errors else 0)
