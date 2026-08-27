# Copilot Studio onboarding preparation

Use current Microsoft Learn documentation during implementation.

Prepare:
- server name
- concise server description that helps orchestration
- Streamable HTTP server URL
- selected authentication method and connection details
- reviewed tool names and descriptions
- list of tools that should be disabled for the target agent
- tool-level input completion and agent behaviour settings
- DLP, environment and connection ownership decisions
- test prompts and expected tool selection

Microsoft Learn states that Copilot Studio can add an existing MCP server through its onboarding wizard or through a custom connector. The current documentation identifies Streamable transport as supported and lists None, API key and OAuth 2.0 as authentication options. A connected MCP server exposes its tools and resources, and all tools are enabled by default until selectively disabled.

For a resource to be used by a Copilot Studio agent, Microsoft Learn says the MCP server owner must configure that resource as an output of a tool.
