---
name: ainex-healthcare-integration-mcp
description: Design, assess and scaffold governed Model Context Protocol servers for healthcare agents using Microsoft Copilot Studio, Oracle Health Millennium/Cerner, Epic, FHIR R4, Azure Health Data Services and approved healthcare APIs. Use for MCP tool catalogues, tool and resource schemas, patient-context controls, authentication, read/write classification, data minimisation, audit, provenance, threat modelling, testing, Copilot Studio onboarding preparation and production-readiness reviews.
---
# Ainex Healthcare Integration MCP Skill

## Purpose
Turn a healthcare integration requirement into a governed MCP server design, tool catalogue, security model, test pack and implementation scaffold.

## Important boundary
This skill prepares architecture and implementation assets. It does not connect to a live EPR, grant access, register an MCP server, approve clinical safety, confirm lawful basis, or authorise production use. Never fabricate endpoints, OAuth scopes, FHIR support, patient permissions or supplier approval. Verify target capabilities from official documentation, the target FHIR CapabilityStatement and accountable owners.

## Trigger examples
- Design a healthcare MCP server for Copilot Studio and Oracle Health.
- Create read-only FHIR tools for Patient, Encounter and Condition.
- Review an MCP server tool catalogue for patient-safety risks.
- Generate a multi-EPR MCP abstraction for Cerner and Epic.
- Define authentication, audit and patient-context controls for healthcare MCP.
- Build a starter MCP server contract without real credentials or patient data.

## Modes
- `screen`: classify use case, data, risk and MCP suitability.
- `design`: create architecture, boundaries and component responsibilities.
- `catalogue`: generate governed tool and resource contracts.
- `secure`: create identity, least-privilege, patient-context and audit controls.
- `test`: generate protocol, functional, safety and resilience tests.
- `review`: compare an existing MCP design against intended controls.
- `scaffold`: generate a safe implementation skeleton using synthetic examples only.
- `onboard`: prepare a Copilot Studio connection checklist without claiming registration succeeded.

## Design principles
1. Expose named, business-specific tools, not an unrestricted generic FHIR proxy.
2. Default the first healthcare implementation to read-only unless controlled write-back is explicitly approved.
3. Require an explicit backend and patient context for every patient-specific tool.
4. Apply resource, operation, search-parameter, field and result-count allowlists.
5. Minimise returned data and do not include raw bundles unless the use case requires and approves them.
6. Keep tool descriptions precise because the agent orchestrator uses them to decide whether to call a tool.
7. Treat every MCP server tool as a governed capability with an owner, data classification, risk level and audit event.
8. Separate protocol errors, authentication failures, FHIR OperationOutcome responses and business-rule failures.
9. Do not place secrets, tokens, real patient identifiers or clinical records in generated assets.
10. Mark outputs as draft until reviewed by integration, security, IG and clinical-safety owners.

## Required facts
Capture when available:
- organisation, sponsor, service owner, clinical owner, DPO/IG and security owner
- users, intended use and prohibited use
- Copilot Studio agent or other MCP client
- backends and exact products/versions
- FHIR versions, base URLs and CapabilityStatements
- MCP transport and server URL
- authentication model between client/server and server/backend
- tool catalogue and read/write classification
- patient and encounter context source
- resource, field, search-parameter and result-count allowlists
- terminology, identifiers and profiles
- cache, retention, region and telemetry rules
- expected volume, latency and availability
- support, incident, release and rollback model

If absent, use `Unknown` or `Evidence required`. Do not guess.

## Workflow
1. Populate `templates/intake.json` from known facts.
2. Run `scripts/build_mcp_assessment.py <intake.json>`.
3. Review generated tool contracts and risk findings.
4. Verify each FHIR resource and interaction against the target server CapabilityStatement.
5. Apply `references/security-controls.md` and `references/test-catalogue.md`.
6. For Copilot Studio, prepare the server name, clear description, server URL and authentication details. Do not claim the server is connected until deployment evidence exists.
7. Keep resources separate from tools. If a Copilot Studio agent must use a resource, design a tool that returns the required resource output.
8. For write tools, add human approval, validation, idempotency, concurrency, provenance, audit and rollback/compensation controls.
9. Run `scripts/validate_generated.py` on all generated output.

## Minimum outputs
- MCP suitability decision
- architecture and trust-boundary summary
- governed tool catalogue
- input/output JSON schemas
- backend routing and FHIR mapping
- authentication and scope matrix
- patient-context and minimisation controls
- audit event contract
- error contract
- protocol and safety test catalogue
- evidence register
- production-readiness decision log

## Copilot Studio compatibility notes
Use current Microsoft documentation as the source of truth. As of the cited Microsoft Learn documentation, Copilot Studio supports the Streamable transport for MCP and its onboarding flow asks for server name, description, URL and authentication. Microsoft documents None, API key and OAuth 2.0 authentication options. Tools are enabled by default when an MCP server is added, so explicitly review and disable tools that the agent should not use.

## Output language
Use British English. Label `Fact`, `Assumption`, `Gap`, `Risk`, `Decision` and `Evidence required`.
