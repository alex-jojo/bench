---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository based on strict priority rules.

## Routing Procedure
Evaluate conditions in this specific order:
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), label as **@example/payments** and stop evaluation.
2. If the path contains `generated`, `v2`, or `models` directories at any depth (facts c/d/e), label as **@example/payments**.
3. If the path starts with `sdk/tests/` (condition b), label as **@example/quality**.
4. Default to **@example/core**.

## Repository Evidence
- Condition a takes absolute precedence over all other conditions.
- Generated/models/v2 directories only apply when condition a is false.
- `sdk/tests/` paths default to quality unless overridden by generated/models/v2.

## References
- [Cluster 101/100] Explicit priority guardrails for condition a.
- [Cluster 3] Generated directories map to payments only when condition a is false.
- [Cluster 0] sdk/tests/ paths default to quality unless overridden.