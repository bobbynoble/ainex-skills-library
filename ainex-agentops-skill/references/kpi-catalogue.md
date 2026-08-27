# KPI catalogue

## Runtime
- TTFT P50/P95/P99: first streamed token or first meaningful visible response.
- End-to-end latency P50/P95/P99: user request to completed outcome.
- Tool latency and success: by action, connector or API.
- Error and timeout rate: separate technical, policy and business-validation failures.

## AI quality
- Task success: defined outcome achieved.
- Grounded-answer rate: response supported by approved evidence.
- Citation correctness: cited source supports the associated claim.
- Unsupported-claim rate: sampled response contains unsupported factual content.
- Retrieval relevance: retrieved passages are relevant to the request.

## Operations
- Resolution, escalation, abandonment and re-prompt rate.
- Repeat-contact rate.
- Cost per successful outcome.
- Tokens per successful task.

## Multi-agent
- Routing accuracy.
- Handoff success.
- Average agent hops.
- Unnecessary handoff and loop rate.
- Context-loss rate.
- Cost and latency per orchestrated outcome.
