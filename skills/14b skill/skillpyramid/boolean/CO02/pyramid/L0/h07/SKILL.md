---
name: CO-co02-h07
description: |
  **Skill:**
---

```markdown
**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper components like `generated` or `models`. This takes precedence over other conditions.  

**Evidence:**  
- Trajectory H07: Path starts with `sdk/src/payments/` (satisfies **a**), so label should be `@example/payments`. The incorrect submission of `@example/sdk-tooling` ignored this rule.  

**Unresolved Alternatives:**  
- Could `generated/models` imply `@example/sdk-tooling`? No, because **a** is evaluated first and overrides other components.  
- Are there exceptions for `generated`/`models`? Not in this instance; **a** is definitive here.  

**Future Guidance:**  
Prioritize **a** (immediate `payments` directory under `sdk/src`/`sdk/tests`) over any deeper components. Only use `@example/sdk-tooling` if **a** is false and `generated`/`models` are present in the path.  
```
