---
name: CO-co05-h03
description: |
  Skill for Path-to-Team Mapping
---

```markdown
# Skill for Path-to-Team Mapping

**Observation**: Paths starting with `sdk/tests/` (condition **b**) map to **@example/quality**, not **@example/sdk-tooling**. The presence of `generated` or `v2` (conditions **c** and **d**) in the path does not override condition **b**. 

**Supporting Evidence**:  
- Trajectory H03: `sdk/tests/orders/v2/generated/...` starts with `sdk/tests/` (condition **b** is true), so the correct team is **@example/quality**, not **@example/sdk-tooling**.  

**Unresolved Alternatives**:  
- If a path starts with `sdk/tests/payments/`, condition **a** would take precedence (maps to **@example/payments**).  
- If none of **a**, **b**, or (**c**/**d**/**e**) are true, default to **@example/core**.  

**Future Guidance**:  
- Prioritize condition **b** (paths starting with `sdk/tests/`) for **@example/quality**.  
- Only use **@example/sdk-tooling** when **c**, **d**, or **e** are true **and** **b** is false.  
```
