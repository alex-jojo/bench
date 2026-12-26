---
name: OD-od01-h07
description: |
  **Skill for Instance H07**
---

**Skill for Instance H07**  
- **Observations**:  
  - `a` (first order) and `b` (Member) are **true**.  
  - `d` (subtotal ≥ 200 CNY) is **false** (only 86 CNY).  
  - `e` (store-brand item) and `f` (weekend) are **true**, but `c` (app order) is **false**.  

- **Condition Mapping**:  
  - **Condition 1**: `a AND b` → "Double points" (applies here, as both are true).  
  - **Condition 2**: `d AND e` → "CNY 20 off" (fails due to `d` being false).  
  - **Condition 3**: `f AND c` → "Free shipping" (fails due to `c` being false).  

- **Conclusion**:  
  The correct promotion is **"Double points"**, as Condition 1 is satisfied. The submitted "CNY 20 off" is invalid because `d` is false.  

- **Unresolved Alternatives**:  
  - No evidence rules out other condition mappings (e.g., `a OR b` instead of `a AND b`).  
  - Default "No promotion" is not triggered, as Condition 1 applies.  

**Future Guidance**: Prioritize `a AND b` for "Double points" when both are true, regardless of other facts.
