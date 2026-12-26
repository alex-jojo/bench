---
name: CO-co02-h16
description: |
  **Skill:**
---

**Skill:**  
If a file path contains the directory component `generated` at any depth, assign it to `@example/sdk-tooling`. This is supported by trajectory H16, where the path included `generated` but was incorrectly labeled as `@example/core`. The presence of `generated` overrides the default and rules out other teams like `@example/core`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v2` or `models` directories (facts d/e) map to specific teams.  
- The default `@example/core` applies only when none of the three conditions (a, b, c) are met.  

**Instance-Specific Guidance:**  
Prioritize `generated` (fact c) in path evaluation. For paths without `generated`, further conditions (e.g., `payments` in `sdk/src/`) may apply.
