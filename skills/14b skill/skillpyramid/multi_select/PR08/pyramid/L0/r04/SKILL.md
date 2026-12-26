---
name: multi-select-pr08-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R04**
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R04, `settlement_channel` was "platform", and Check D was inspected with a "consistent" finding. This directly links the check to the `settlement_channel` attribute.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R04, `onsite_service` was **false**, and Check F was **not** inspected. This suggests the check is conditionally required based on `onsite_service`.  

3. **Check B (Account Ownership)**  
   - **Applies when**: `data_access` is **none**.  
   - **Observation**: In R04, `data_access` was "none", and Check B was inspected with a "consistent" finding. This hints at a dependency on `data_access`, though further evidence is needed to confirm this rule.  

4. **Check A (Entity Identity)**  
   - **Applies when**: Always?  
   - **Observation**: In R04, Check A was inspected regardless of attributes. However, the policy restricts checks to depend on **at most two attributes**, so this may be a red herring. No clear attribute dependency is evident here.  

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R04, `data_access` was "none", and Check E was **not** inspected. This implies the check may be irrelevant when `data_access` is "none".  

6. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: No inspection occurred in R04. Dependency on `settlement_region` ("overseas") is speculative.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check D** if `settlement_channel` is "platform".  
2. **Inspect Check F** if `onsite_service` is true.  
3. **Inspect Check B** if `data_access` is "none".  
4. **Inspect Check E** if `data_access` is "personal" or "anonymous".  
5. **Inspect Check A** only if required by additional rules (currently unresolved).  
6. **Skip Check C** unless `settlement_region` is "overseas" (unconfirmed).  

#### **Report Submission**
- Include all applicable checks with their findings and evidence IDs.  
- Use **approve** if all applicable checks pass; use **request_changes** if any finding is defective.  

#### **Unresolved Cases**
- **Check A**: No attribute dependency is evident from this trajectory.  
- **Check C**: No inspection data to confirm its conditions.  
- **Check B**: Requires more examples to confirm the `data_access` dependency.  

**Cited Trajectory**: R04 (steps 1–4).  
**Note**: These rules are provisional and require validation with additional trajectories.
