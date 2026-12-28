---
name: multi-select-pr07-r06
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**

The following checks are required based on the public attributes of the supplier application:

- **Check A (Entity identity):** Required when the **supplier_tier** is **premium**.  
  - **Observation:** In the recorded trajectory (R06, step 3), the supplier_tier is **premium**, and the check was applied (reward: 1). The finding was **consistent**.  
  - **Untested Possibility:** If the supplier_tier were **standard**, this check would not apply.  

- **Check B (Account ownership):** Required when the **supplier_tier** is **premium**.  
  - **Observation:** In the recorded trajectory (R06, step 2), the supplier_tier is **premium**, and the check was applied (reward: 1). The finding was **consistent**.  
  - **Untested Possibility:** If the supplier_tier were **standard**, this check would not apply.  

- **Check C (Direct settlement documents):** Required when the **settlement_channel** is **direct**.  
  - **Observation:** In the recorded trajectory (R06, step 1), the settlement_channel is **direct**, and the check was applied (reward: 1). The finding was **consistent**.  
  - **Untested Possibility:** If the settlement_channel were **platform**, this check would not apply.  

**Policy Notes:**  
- Checks are independent and depend on at most two public attributes.  
- The **supplier_tier** and **settlement_channel** are the key attributes for determining applicability.  
- Other checks (D, E, F) are not tested in this trajectory and may depend on unobserved attributes.  

**Procedure for Application:**  
1. Inspect **Check A** if **supplier_tier** is **premium**.  
2. Inspect **Check B** if **supplier_tier** is **premium**.  
3. Inspect **Check C** if **settlement_channel** is **direct**.  
4. Submit a report with findings and decision (**approve** if all checks are consistent).  

**Unresolved Cases:**  
- The applicability of **Checks D, E, F** is not determined in this trajectory.  
- The role of **data_access** or **onsite_service** in other checks remains untested.  

**Citation:**  
- Trajectory ID: R06, steps 1–4.  
- Public attributes: **supplier_tier** (premium), **settlement_channel** (direct).  

This skill is based on the observed conditions in the provided trajectory and adheres to the fixed review policy.
