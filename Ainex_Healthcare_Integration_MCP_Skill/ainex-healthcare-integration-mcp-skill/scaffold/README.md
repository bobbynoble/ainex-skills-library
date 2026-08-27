# Safe implementation scaffold

This directory intentionally contains contracts and pseudocode guidance rather than a live EPR connector.

Use the generated tool JSON files to implement an MCP server using an approved SDK and hosting platform. The implementation must:
- use Streamable HTTP for the Copilot Studio connection where current Microsoft documentation requires it
- implement initialise, tool discovery and tool invocation according to the selected MCP SDK
- authenticate callers and authorise each tool
- validate all inputs against the generated schema
- route only to approved backends
- apply resource, field, search-parameter and result-count allowlists
- validate patient context
- map backend errors to the stable error contract
- emit the minimised audit event
- exclude secrets and patient payloads from logs

Do not deploy the scaffold unchanged. Complete environment-specific supplier registration, security, privacy, clinical-safety and operational review first.
