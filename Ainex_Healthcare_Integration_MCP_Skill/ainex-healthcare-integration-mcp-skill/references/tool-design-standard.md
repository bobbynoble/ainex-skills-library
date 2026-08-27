# Healthcare MCP tool design standard

## Naming
Use stable lower_snake_case names that describe a bounded outcome, for example:
- get_patient_summary
- list_patient_encounters
- search_patient_conditions
- list_patient_documents
- get_diagnostic_report
- check_epr_connection

Avoid names such as `query_fhir`, `execute_request`, `run_url` or `get_any_resource` because those imply unrestricted behaviour.

## Description
State:
- who should use the tool
- what the tool returns
- required patient/encounter context
- what the tool must not be used for
- whether the result is read-only or consequential

## Inputs
- Use explicit identifiers and validated enums.
- Do not accept arbitrary endpoint URLs, resource types, query strings or FHIR search expressions.
- Constrain date ranges, result counts and code systems.
- Require a purpose or case correlation ID when organisational policy requires it.

## Outputs
- Return a minimised, stable contract rather than a raw FHIR Bundle by default.
- Include source system, resource identifiers, timestamps, status, warnings and correlation ID.
- Distinguish no data from access denied, backend unavailable and invalid request.
- Do not expose tokens, secrets, internal stack traces or unnecessary patient fields.

## Tool classification
Every tool records:
- owner
- backend
- resources and interactions
- read/write
- patient-data classification
- clinical influence
- human approval
- allowed agents and user roles
- audit event
- retention/cache rule
- test owner
