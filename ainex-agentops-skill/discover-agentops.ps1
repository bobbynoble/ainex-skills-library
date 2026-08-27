param([string]$TenantId="7a5dc099-b7ee-46b9-989b-c7ec53d9953b")
$ErrorActionPreference='Continue'
Write-Host 'AINEX AGENTOPS DISCOVERY' -ForegroundColor Cyan
az login --tenant $TenantId | Out-Null
Write-Host "`nCurrent account" -ForegroundColor Yellow
az account show --query "{SubscriptionName:name,SubscriptionId:id,TenantId:tenantId}" -o json
Write-Host "`nApplication Insights resources" -ForegroundColor Yellow
az resource list --resource-type "microsoft.insights/components" --query "[].{Name:name,ResourceGroup:resourceGroup,Id:id}" -o table
Write-Host "`nSelected Application Insights App ID" -ForegroundColor Yellow
az resource show --resource-group "rg-fhir-sandbox-rn" --name "FHIR" --resource-type "microsoft.insights/components" --query "{Name:name,AppId:properties.AppId,ResourceGroup:resourceGroup}" -o json
Write-Host "`nPower Platform environments" -ForegroundColor Yellow
if (Get-Command pac -ErrorAction SilentlyContinue) { pac admin list } else { Write-Warning 'Power Platform CLI not found. Install it, then run: pac admin list' }
