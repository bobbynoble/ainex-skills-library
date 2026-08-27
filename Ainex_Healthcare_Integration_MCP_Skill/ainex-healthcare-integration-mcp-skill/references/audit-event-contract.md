# Audit event contract

Recommended fields for each MCP tool invocation:
- timestamp UTC
- correlation ID and journey ID
- MCP server and tool version
- calling agent and connection identity
- user/service identity where available and authorised
- purpose/case reference where required
- backend system
- patient and encounter context references, minimised or pseudonymised in telemetry
- tool name and classification
- requested resource and interaction
- result count
- outcome: success, no-data, denied, invalid, timeout, dependency-error
- backend status or OperationOutcome category
- latency
- approval reference for consequential actions
- release version

Do not store access tokens, secrets or unnecessary clinical content in the audit event.
