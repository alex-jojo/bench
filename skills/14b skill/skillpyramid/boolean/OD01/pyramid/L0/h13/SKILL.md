---
name: OD-od01-h13
description: |
  **Skill for Instance H13**
---

**Skill for Instance H13**  
- **Observations**:  
  - `c` (App order) and `d` (subtotal ≥ CNY 200) are **true**.  
  - `b` (Membership = "Member") is **false** (customer is "Regular customer").  
  - `f` (Weekend order) is **false** (order on Wednesday).  
  - `e` (Store-brand item) is **true** but unused in this case.  

- **Provisional Rule**:  
  If **`c` AND `d`** are true, apply **"CNY 20 off"**.  

- **Untested Possibilities**:  
  - Whether `e` (store-brand item) interacts with other conditions (e.g., `f` for free shipping).  
  - Whether `b` (membership status) affects promotions if the customer were a "Member" instead of "Regular customer".  

- **Evidence Rules Out**:  
  - The default "No promotion" (since Condition 1 applies).  
  - "Double points" (requires `b` = "Member", which is false).  
  - "Free shipping" (requires `e` AND `f`, but `f` is false).  

**Guidance for Future Cases**:  
Prioritize checking **`c` AND `d`** for "CNY 20 off". If false, evaluate other conditions (e.g., `e` AND `f` for free shipping, or `b` for double points). Default to "No promotion" only if all three conditions are false.
