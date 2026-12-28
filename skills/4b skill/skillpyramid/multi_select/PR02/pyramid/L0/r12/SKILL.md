---
name: multi-select-pr02-r12
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  
Based on the recorded trajectory (ID: R12, Step 4), the following rules are inferred for check applicability, grounded in the public attributes and observed outcomes:  

---

#### **Check A: Entity Identity**  
- **Applicability Condition**:  
  - **Data Access**: `anonymous` (from the application profile).  
  - **Supplier Tier**: `standard` (from the application profile).  
- **Observation**:  
  - The check was applied (reward: 1).  
  - **Finding**: `subject_identity_mismatch` (applicant name `S1` vs. credential name `S2`).  
  - **Evidence**: `V3`.  
- **Conclusion**:  
  - The check is **required** when `data_access = "anonymous"` and `supplier_tier = "standard"`.  
  - The mismatch indicates a material defect, but the check itself is valid under these conditions.  

---

#### **Check B: Account Ownership**  
- **Applicability Condition**:  
  - **Supplier Tier**: `standard` (from the application profile).  
- **Observation**:  
  - The check was applied (reward: 1).  
  - **Finding**: `consistent` (account owner entity ID matches applicant’s entity ID).  
  - **Evidence**: `V2`.  
- **Conclusion**:  
  - The check is **required** when `supplier_tier = "standard"`.  
  - The outcome (`consistent`) aligns with the policy, but no further evidence is provided for other tiers.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability Condition**:  
  - **Settlement Channel**: `platform` (from the application profile).  
- **Observation**:  
  - The check was applied (reward: 1).  
  - **Finding**: `consistent` (authorizing entity matches, signature verified).  
  - **Evidence**: `V1`.  
- **Conclusion**:  
  - The check is **required** when `settlement_channel = "platform"`.  
  - The outcome (`consistent`) confirms validity under this condition.  

---

### **Unresolved Cases and Ambiguities**  
1. **Check C: Direct Settlement Documents**  
   - **Unobserved**: Not inspected in the trajectory.  
   - **Possible Conditions**: Could depend on `settlement_region` (e.g., `overseas`) or `settlement_channel` (`direct`).  
   - **Note**: No evidence to confirm applicability.  

2. **Check E: Data Processing Terms**  
   - **Unobserved**: Not inspected.  
   - **Possible Conditions**: Might relate to `data_access` (`anonymous` or `personal`).  
   - **Note**: No evidence to confirm applicability.  

3. **Check F: Onsite Staff Credentials**  
   - **Unobserved**: Not inspected.  
   - **Possible Conditions**: Could depend on `onsite_service` (`false` in this case).  
   - **Note**: No evidence to confirm applicability.  

---

### **Policy Constraints**  
- Each check is **independent** and depends on **at most two public attributes**.  
- **No attribute** (e.g., entity IDs) directly influences applicability, as per the policy.  
- **Material defects** (e.g., `subject_identity_mismatch` for Check A) do not negate the check’s applicability.  

---

### **Procedure for New Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks** based on the public attributes:  
   - **Check A**: If `data_access = "anonymous"` and `supplier_tier = "standard"`.  
   - **Check B**: If `supplier_tier = "standard"`.  
   - **Check D**: If `settlement_channel = "platform"`.  
3. **Submit a report** with findings and evidence IDs, using `request_changes` if any defect is found.  

### **Citation**  
- Trajectory: R12 (Steps 1–4).  
- Key observations: Check A (V3), Check B (V2), Check D (V1).  
- Unresolved: Checks C, E, F (no evidence in this trajectory).  

This skill is provisional and may require further validation with additional trajectories.
