---
name: OD-od02-h06
description: |
  **Skill for Instance H06**
---

**Skill for Instance H06**  
If the customer is a first-time order (a) **and** a member (b), then "Double points" is applied.  

**Observations from H06**:  
- `a` (first order) and `b` (member) are both true.  
- `c` (app order) is false (website), `d` (subtotal ≥ 200) is false (86 CNY), `e` (store-brand item) is false (third-party only), and `f` (weekend) is true (Saturday).  

**Untested possibilities**:  
- Whether other combinations (e.g., `f` alone or with other facts) could also trigger "Double points" in other cases.  

**Evidence rules out**:  
- Conditions relying on `c`, `d`, or `e` being true, as they are false here.  

**Guidance for future cases**:  
Prioritize checking if `a` and `b` are both true first, as this combination directly maps to "Double points" in this instance. If not, evaluate other conditions involving `f`, `d`, or `c` in order.
