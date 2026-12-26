---
name: OD-od01-h17
description: |
  **Skill for Instance H17**
---

**Skill for Instance H17**  
When the customer is a **Member** (`b`) **AND** the merchandise subtotal is **≥ CNY 200** (`d`), apply **"CNY 20 off"**.  

- **Supporting Trajectory ID**: H17  
- **Observations**:  
  - `b` (Member) and `d` (subtotal ≥ 200) are both true.  
  - Other facts (`a`, `c`, `e`, `f`) are false and do not conflict with this rule.  
- **Unresolved Alternatives**:  
  - The exact combination of facts in the three conditions is unknown, but this rule is consistent with the correct feedback.  
  - Other conditions (e.g., involving `c`, `e`, or `f`) remain untested in this case.  

**Guidance**: Prioritize checking `b` and `d` first for "CNY 20 off" in future cases.
