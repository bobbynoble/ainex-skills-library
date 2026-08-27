import argparse, json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--subscription-id',required=True); p.add_argument('--tenant-id',required=True)
p.add_argument('--location',default='uksouth'); p.add_argument('--resource-group',default='rg-ainex-agentops')
p.add_argument('--base-name',default='ainex-agentops'); p.add_argument('--app-insights-name',default='')
p.add_argument('--app-insights-resource-group',default=''); p.add_argument('--app-insights-app-id',default='')
p.add_argument('--dataverse-url',default='')
a=p.parse_args()
cfg=vars(a); cfg['mode']='live' if a.app_insights_app_id else 'sample'
out=Path.cwd()/'generated-config.json'; out.write_text(json.dumps(cfg,indent=2),encoding='utf-8')
tmpl=(Path(__file__).parent.parent/'templates'/'discover-agentops.ps1.tmpl').read_text(encoding='utf-8')
tmpl=tmpl.replace('{{TENANT_ID}}',a.tenant_id).replace('{{APP_INSIGHTS_RG}}',a.app_insights_resource_group).replace('{{APP_INSIGHTS_NAME}}',a.app_insights_name)
(Path.cwd()/'discover-agentops.ps1').write_text(tmpl,encoding='utf-8')
cmd=f'.\\deploy.ps1 `\n  -SubscriptionId "{a.subscription_id}" `\n  -ResourceGroup "{a.resource_group}" `\n  -Location "{a.location}" `\n  -BaseName "{a.base_name}"'
if a.app_insights_app_id: cmd+=f' `\n  -AppInsightsAppId "{a.app_insights_app_id}"'
if a.dataverse_url: cmd+=f' `\n  -DataverseUrl "{a.dataverse_url}"'
(Path.cwd()/'deploy-command.ps1').write_text(cmd+'\n',encoding='utf-8')
print(out); print(Path.cwd()/'discover-agentops.ps1'); print(Path.cwd()/'deploy-command.ps1')
