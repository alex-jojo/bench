---
name: OD-od03-h02
description: |
  **Skill for Instance H02**
---

**Skill for Instance H02**  
If the customer is a **Member** (`b`) **and** the order was placed on **Saturday/Sunday** (`f`), apply **Free shipping**.  

**Observations from H02**:  
- `b` (Member) and `f` (Saturday) are **true**.  
- Other facts (`a`, `c`, `d`, `e`) are **false**.  
- The correct promotion was **Free shipping**, confirming the condition `b AND f` maps to this label.  

**Unresolved Alternatives**:  
- No other conditions are tested here. For example, a condition combining `d` (subtotal ≥ 200) with `c` (app) might exist but is not confirmed.  
- The default "No promotion" remains untested in this case.  

**Future Guidance**:  
Prioritize checking `b AND f` for **Free shipping**. If false, evaluate other conditions (e.g., `d AND c` for "CNY 20 off" or `e AND a` for "Double points"). Use the default only if all conditions fail.
