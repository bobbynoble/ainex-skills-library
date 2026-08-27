# Security and governance controls

## MCP client to server
- Use an approved server URL and transport.
- Record and test the selected Copilot Studio authentication model.
- Restrict which agents and connections can use the server.
- Review all discovered tools and disable unnecessary tools.

## MCP server to EPR/FHIR backend
- Use separate backend registrations and credentials by environment.
- Store credentials in an approved secret store.
- Apply least-privilege scopes and backend permissions.
- Validate token issuer, audience, expiry and scopes where applicable.
- Do not forward client credentials directly to the backend unless the approved design explicitly requires delegated identity.

## Patient safety and privacy
- Require validated patient context for patient-specific tools.
- Prevent arbitrary resource, field and search access.
- Enforce field, parameter, date-range and result-count allowlists.
- Minimise response data and logs.
- Define cache, retention and deletion rules.
- Complete DPIA, threat model and clinical-safety applicability review where required.

## Operational security
- Rate limit by agent, connection, user and backend where supported by the design.
- Use timeouts, retries with limits and circuit-breaker behaviour.
- Record audit events without copying full patient payloads into telemetry.
- Monitor tool discovery changes, backend changes and unexpected tool-call patterns.
- Version tool contracts and support rollback.
