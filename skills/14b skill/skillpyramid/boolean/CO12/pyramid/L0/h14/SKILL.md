---
name: CO-co12-h14
description: |
  **Skill:**
---

**Skill:**  
If a file path contains a `v2` directory component at any depth, the owning team is `@example/sdk-tooling`, even if the path also includes `payments` under `sdk/src/`. This overrides the `payments` directory rule.  

**Supporting Trajectory:**  
- **H14** confirms that `v2` in the path (`sdk/src/payments/v2/...`) takes precedence over the `payments` module rule, leading to the correct label `@example/sdk-tooling` instead of `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet determines how `generated` or `models` directories interact with other conditions.  
- The role of `@example/core` remains untested in this instance.
