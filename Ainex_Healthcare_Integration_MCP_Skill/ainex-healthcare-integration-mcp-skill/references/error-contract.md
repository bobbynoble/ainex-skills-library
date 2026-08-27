# Error contract

Use stable categories:
- INVALID_INPUT
- PATIENT_CONTEXT_REQUIRED
- ENCOUNTER_CONTEXT_REQUIRED
- ACCESS_DENIED
- INSUFFICIENT_SCOPE
- RESOURCE_NOT_ALLOWED
- SEARCH_PARAMETER_NOT_ALLOWED
- RESULT_LIMIT_EXCEEDED
- NO_DATA
- BACKEND_TIMEOUT
- BACKEND_UNAVAILABLE
- FHIR_OPERATION_OUTCOME
- CONFLICT
- VALIDATION_FAILED
- APPROVAL_REQUIRED
- INTERNAL_ERROR

Return:
- category
- user-safe message
- retryable true/false
- correlation ID
- backend code only when safe
- OperationOutcome issue summary when relevant

Do not return secrets, internal stack traces or raw patient payloads in error responses.
