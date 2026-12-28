---
name: multi-select-pr07-r15
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

**Observations Established for Recorded Conditions:**  
In the recorded trajectory (R15), the application has the following attributes:  
- **settlement_region**: overseas  
- **settlement_channel**: direct  
- **data_access**: personal  
- **onsite_service**: true  
- **supplier_tier**: standard  

The checks applied and their outcomes are:  
- **Check A (Entity identity)**: Applied, consistent (reward 1).  
- **Check B (Account ownership)**: Applied, consistent (reward 1).  
- **Check C (Direct settlement documents)**: Applied, consistent (reward 1).  
- **Check D (Platform payment authorization)**: Not applied (reward 0).  
- **Check E (Data processing terms)**: Applied, consistent (reward 1).  
- **Check F (Onsite staff credentials)**: Applied, consistent (reward 1).  

**Rules Derived from Evidence:**  
1. **Check D (Platform payment authorization)** is **not applicable** when **settlement_channel is direct**.  
   - **Evidence**: In this case, the application has `settlement_channel: direct`, and the first valid inspection of Check D yielded a reward of 0, indicating it is not required under these conditions.  
   - **Untested possibility**: If `settlement_channel` were `platform`, Check D might be required. However, this remains untested in the current trajectory.  

2. **Check C (Direct settlement documents)** is **applicable** when **settlement_channel is direct**.  
   - **Evidence**: The application has `settlement_channel: direct`, and Check C was applied and found consistent.  

3. **Check E (Data processing terms)** is **applicable** when **data_access is personal**.  
   - **Evidence**: The application has `data_access: personal`, and Check E was applied and found consistent.  

4. **Check F (Onsite staff credentials)** is **applicable** when **onsite_service is true**.  
   - **Evidence**: The application has `onsite_service: true`, and Check F was applied and found consistent.  

5. **Check A (Entity identity)** and **Check B (Account ownership)** are **always applicable** (no conditional attributes identified in this trajectory).  
   - **Evidence**: Both checks were applied and found consistent regardless of the attributes.  

**Unresolved Cases:**  
- **Check D**: The policy for `settlement_channel: platform` remains untested.  
- **Check A/B**: No explicit attributes (e.g., `supplier_tier`) were identified as determining their applicability in this case.  

**Final Decision for New Applications:**  
For a new application, apply checks based on the following rules:  
- **Check A**: Always apply.  
- **Check B**: Always apply.  
- **Check C**: Apply if `settlement_channel: direct`.  
- **Check D**: Do not apply if `settlement_channel: direct`.  
- **Check E**: Apply if `data_access: personal`.  
- **Check F**: Apply if `onsite_service: true`.  

**Report Submission Example:**  
If all checks are applied and findings are consistent, submit `approve`. If any check is defective (e.g., Check D is applied when `settlement_channel: direct`), submit `request_changes`.  

**Citation:** Trajectory R15, steps 1–7.
