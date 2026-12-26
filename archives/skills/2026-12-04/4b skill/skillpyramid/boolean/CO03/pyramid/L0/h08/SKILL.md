---
name: CO-co03-h08
description: |
  The path `sdk/src/payments/v1/generated/models/refund.py` satisfies condition **a** first: the directory immediately after `sdk/src/` is `payments`, which maps to the `@example/payments` team. While other conditions (e.g., `generated`, `models`, or `v2`) are present, they are evaluated **after** condition **a**, so they do not override the initial match. The feedback confirms the correct label, validating that the team is `@example/payments`.
---

The path `sdk/src/payments/v1/generated/models/refund.py` satisfies condition **a** first: the directory immediately after `sdk/src/` is `payments`, which maps to the `@example/payments` team. While other conditions (e.g., `generated`, `models`, or `v2`) are present, they are evaluated **after** condition **a**, so they do not override the initial match. The feedback confirms the correct label, validating that the team is `@example/payments`.

**Skill**:  
If a file path starts with `sdk/src/payments/` (regardless of subdirectories), the team is `@example/payments`.  
**Unresolved Alternative**: If the path contains `generated` or `models` directories, it could ambiguously align with other teams, but condition **a** takes precedence.  
**Instance Guidance**: Always check condition **a** first for `payments`-related paths.
