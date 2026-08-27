---
name: ainex-agentops-dashboard
description: Design, configure and deploy a Microsoft-first Agent Operations Centre for Copilot Studio agents. Use when a user asks for agent observability, KPI dashboards, TTFT, latency, groundedness, tool success, cost per outcome, A2A handoffs, routing accuracy, Dataverse analytics, Application Insights telemetry, Power BI measures, or an Azure deployment package.
---
# Ainex AgentOps Dashboard Skill

## Purpose
Create a deployment-ready observability and KPI solution for Copilot Studio and multi-agent estates. The skill produces a consistent telemetry contract, deployment configuration, dashboard assets and validation report.

## Trigger examples
- Build an observability dashboard for my Copilot Studio agents.
- Add TTFT, P95 latency and cost per successful outcome.
- Create A2A routing and handoff KPIs.
- Generate a deployment script for my Azure and Dataverse environment.
- Review whether my Agent Operations dashboard is configured correctly.

## Required inputs
Use values already provided in the conversation. Never ask again for a known value.

- Azure subscription ID
- Azure tenant ID
- Azure region, default `uksouth`
- New or existing deployment resource group
- Application Insights resource name and resource group
- Application Insights App ID, if available
- Dataverse environment URL, if available
- Agent names and telemetry requirements, if available

If App ID or Dataverse URL is absent, generate a discovery script and keep sample mode enabled. Do not invent tenant values.

## Workflow
1. Read the user request and classify it as `discover`, `deploy`, `configure`, `validate`, or `design`.
2. Run `scripts/build_config.py` with every known tenant value.
3. For discovery, return the generated PowerShell discovery script.
4. For deployment, copy the deployment template, substitute the generated configuration, and return a ZIP.
5. For design, use the KPI catalogue in `references/kpi-catalogue.md`.
6. For validation, run `scripts/validate_config.py` and report errors and warnings separately.
7. Never claim a dashboard is live unless deployment output proves it.
8. Never expose secrets, connection strings or transcript content in client-side code.

## KPI minimum set
Every dashboard should include:
- Task success rate
- TTFT P50 and P95, or time to first meaningful response when streaming is unavailable
- End-to-end latency P50 and P95
- Tool success and tool latency
- Grounded-answer rate
- Citation correctness where citations are required
- Unsupported-claim rate
- Cost per successful outcome
- Human escalation and abandonment
- A2A handoff success, routing accuracy, average hops and loop rate for multi-agent solutions

## Output standards
- Use British English.
- Use Microsoft-style names and a restrained palette.
- Mark sample, estimated and live values clearly.
- Report latency with percentiles, not only averages.
- Separate technical, quality, operational and business KPIs.
- State all assumptions.
- Include a rollback path and RBAC notes in deployment artefacts.

## Security controls
- Prefer managed identity over stored credentials.
- Use least privilege for Application Insights and Dataverse.
- Do not put Dataverse tokens or secrets in the browser.
- Treat conversation transcripts as potentially sensitive.
- Use aggregated or redacted telemetry for dashboards unless detailed access is explicitly authorised.

## Commands
Build configuration:
```bash
python scripts/build_config.py --subscription-id <id> --tenant-id <id> --location uksouth --resource-group rg-ainex-agentops --app-insights-name FHIR --app-insights-resource-group rg-fhir-sandbox-rn
```

Validate configuration:
```bash
python scripts/validate_config.py generated-config.json
```
