import json, re, sys
from pathlib import Path
cfg=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
errs=[]; warns=[]
guid=re.compile(r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$')
for k in ('subscription_id','tenant_id'):
    if not guid.match(cfg.get(k,'')): errs.append(f'{k} is not a valid GUID')
if cfg.get('location') not in ('uksouth','ukwest','northeurope','westeurope'): warns.append('Confirm the selected region meets data residency and service availability requirements')
if not cfg.get('app_insights_app_id'): warns.append('Application Insights App ID missing: deployment will use sample mode')
if not cfg.get('dataverse_url'): warns.append('Dataverse URL missing: Dataverse enrichment will not be configured')
if cfg.get('dataverse_url') and not cfg['dataverse_url'].startswith('https://'): errs.append('Dataverse URL must start with https://')
print(json.dumps({'valid':not errs,'errors':errs,'warnings':warns},indent=2))
sys.exit(1 if errs else 0)
