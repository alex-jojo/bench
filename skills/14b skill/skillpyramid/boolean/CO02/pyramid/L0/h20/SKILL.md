---
name: CO-co02-h20
description: |
  Provisional Skill
---

```markdown
### Provisional Skill

**Observation:**  
When the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), the correct team is `@example/payments`, even if the path starts with `sdk/tests/` (condition **b**) or includes generated/test files (conditions **c**, **e**, **f**). 

**Evidence:**  
- Trajectory H20: Path `sdk/tests/payments/...` satisfies **a** (directory after `sdk/tests/` is `payments`).  
- Submission of `@example/sdk-tooling` was marked incorrect, confirming **a** overrides other conditions like **b** or **c**.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether generated/test files (conditions **c**, **e**, **f**) would override **a** in other contexts.  
- No data yet on how `@example/core` or `@example/quality` are prioritized against **a**.  

**Future Guidance:**  
Prioritize **a** (payments directory) over **b** (tests path) or **c**/**e**/**f** (generated/models/test files). Default to `@example/payments` if **a** is true.  
```
