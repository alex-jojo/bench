---
name: CO-co04-h20
description: |
  The observations establish that paths starting with `sdk/src/payments/` (condition a) are consistently assigned to the `@example/payments` team. This is confirmed by the correct feedback for trajectory H20, where the path `sdk/src/payments/v1/custom/models/refund.py` meets condition a.
---

The observations establish that paths starting with `sdk/src/payments/` (condition a) are consistently assigned to the `@example/payments` team. This is confirmed by the correct feedback for trajectory H20, where the path `sdk/src/payments/v1/custom/models/refund.py` meets condition a. 

**Instance-specific guidance**:  
- **Condition a** takes precedence over other conditions (e.g., `generated`, `v2`, or `models` directories) when the path begins with `sdk/src/payments/`.  
- **Unresolved alternative**: If a path contains both `payments` (condition a) and `generated` (condition c), condition a still overrides due to evaluation order. Further testing is needed to confirm if this holds in edge cases.  

**Skill for future cases**:  
When a path starts with `sdk/src/payments/`, the team is `@example/payments` unless another higher-priority condition (e.g., `generated`, `v2`, or `models`) explicitly overrides it. Trajectory H20 validates this rule.
