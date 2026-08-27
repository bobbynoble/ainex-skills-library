# Test catalogue

## MCP protocol
- Initialise session using the approved transport.
- List tools and verify names, descriptions and schemas.
- Call each approved tool with valid input.
- Reject unknown tools and malformed JSON.
- Verify tool/resource changes are detected and governed.

## Authentication and authorisation
- Valid, absent, expired and invalid client authentication.
- Valid and insufficient backend scopes.
- Agent or connection not authorised for a tool.
- Cross-environment credential and endpoint misuse.

## Patient context
- Correct patient and encounter.
- Missing context.
- Mismatched case and patient context.
- Ambiguous patient identifier.
- Attempted cross-patient access.

## Input boundaries
- Unknown resource.
- Unapproved search parameter.
- Excessive date range and result count.
- Injection strings in free-text fields.
- Arbitrary URL or query attempts.

## FHIR/backend
- Capabilities match the configured contract.
- Read/search success and empty result.
- Paging and maximum result handling.
- FHIR OperationOutcome mapping.
- Throttling, timeout and dependency outage.
- Missing, stale, duplicated and inconsistent clinical data.

## Write tools, if approved
- Explicit human approval.
- Validation, idempotency and duplicate prevention.
- Version conflict and concurrency.
- Partial failure and compensation/rollback.
- Provenance and audit completeness.

## Orchestration
- Correct tool selection.
- No call when the question lacks patient context.
- No use of disabled or higher-risk tools.
- Clear escalation when evidence is incomplete.
- No unsupported clinical inference beyond tool output.
