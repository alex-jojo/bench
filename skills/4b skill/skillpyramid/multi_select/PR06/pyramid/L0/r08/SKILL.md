---
name: multi-select-pr06-r08
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules**
1. **Check B (Account ownership)**  
   - **Applies when**: The account owner's entity ID matches the applicant's entity ID.  
   - **Evidence**: In the trajectory (R08, step 1), the check was applied and found consistent (reward 1). This confirms the check is always required, regardless of attributes, as it is independent of the five public attributes.  

2. **Check C (Direct settlement documents)**  
   - **Applies when**: The `settlement_channel` is "direct".  
   - **Evidence**: In the trajectory (R08, step 2), the check was applied and found consistent (reward 1). The `settlement_channel` is "direct", so the check is required when the channel is direct.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Evidence**: In the trajectory (R08, step 3), the check was applied but found invalid (reward 0). The `onsite_service` is `false`, so the check is **not required** when the supplier provides all services off-site.  

4. **Unverified Checks**  
   - **Check A (Entity identity)**: No evidence in this trajectory. The check may depend on attributes like `supplier_tier` or `data_access`, but no observations are provided.  
   - **Check D (Platform payment authorization)**: No evidence in this trajectory. The check may depend on `settlement_channel` being "platform", but the channel here is "direct".  
   - **Check E (Data processing terms)**: No evidence in this trajectory. The check may depend on `data_access` being "personal" or "anonymous", but the access here is "none".  

#### **Key Distinctions**
- **Tested Possibility**: Check B is always required, as confirmed by the trajectory.  
- **Ruled Out**: Check F is not required when `onsite_service` is `false` (as in this case).  

#### **Procedure for Applying Rules**
1. **Check B**: Always apply, as it is independent of attributes.  
2. **Check C**: Apply if `settlement_channel` is "direct".  
3. **Check F**: Apply only if `onsite_service` is `true`.  
4. **Other Checks**: Inspect based on unresolved conditions (e.g., Check A may depend on `supplier_tier` or `data_access`, but no evidence is available in this trajectory).  

#### **Report Submission**
- **Include**: Checks B and C (applied and consistent).  
- **Decision**: `approve` (no defects found in applied checks).  
- **Excluded**: Check F (not required due to `onsite_service` being `false`).  

#### **Unresolved Cases**
- The applicability of Checks A, D, and E depends on attributes not observed in this trajectory. Further evidence is needed to determine their conditions.  

**Cited Trajectory**: R08 (steps 1–4).  
**Observations**: Check B (reward 1), Check C (reward 1), Check F (reward 0).
