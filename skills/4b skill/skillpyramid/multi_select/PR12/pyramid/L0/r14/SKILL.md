---
name: multi-select-pr12-r14
description: |
  Skill: Supplier Application Review Applicability Rules
---

### Skill: Supplier Application Review Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Reason**: The check was applied (reward = 1) and found a mismatch, indicating it is always required regardless of attributes.  
   - **Evidence**: Trajectory `R14`, Step 6.  

2. **Check B (Account Ownership)**  
   - **Required if `supplier_tier == "premium"`**  
   - **Reason**: The check was applied (reward = 1) when `supplier_tier` was "premium".  
   - **Evidence**: Trajectory `R14`, Step 4.  

3. **Check C (Direct Settlement Documents)**  
   - **Not Required if `settlement_channel == "direct"`**  
   - **Reason**: The check was applied (reward = 0), indicating it does not apply when `settlement_channel` is "direct".  
   - **Evidence**: Trajectory `R14`, Step 5.  

4. **Check D (Platform Payment Authorization)**  
   - **Not Required if `settlement_channel == "direct"`**  
   - **Reason**: The check was applied (reward = 0), indicating it does not apply when `settlement_channel` is "direct".  
   - **Evidence**: Trajectory `R14`, Step 3.  

5. **Check E (Data Processing Terms)**  
   - **Required if `data_access == "personal"`**  
   - **Reason**: The check was applied (reward = 1) when `data_access` was "personal".  
   - **Evidence**: Trajectory `R14`, Step 1.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required if `onsite_service == true`**  
   - **Reason**: The check was applied (reward = 1) when `onsite_service` was true.  
   - **Evidence**: Trajectory `R14`, Step 2.  

---

#### **Unresolved Cases**
- **Check A**: While applied in this case, the policy may require further validation for other scenarios (e.g., non-"premium" tiers or non-"personal" data access).  
- **Check C/D**: The evidence rules out their applicability when `settlement_channel == "direct"`, but no explicit rule is provided for other `settlement_channel` values (e.g., "platform").  

---

#### **Procedure for Application**
1. **Inspect Checks**:  
   - **A**: Always required.  
   - **B**: If `supplier_tier == "premium"`.  
   - **E**: If `data_access == "personal"`.  
   - **F**: If `onsite_service == true`.  
   - **C/D**: Skip if `settlement_channel == "direct"`.  

2. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any check returns a defective finding (e.g., Check A's mismatch).  
   - Complete all applicable checks even if defects are found.  

3. **Final Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check is defective (e.g., Check A's mismatch).  

---

#### **Key Observations**
- **Check A** is always required, but its finding (mismatch) is a material defect.  
- **Check B** is tied to `supplier_tier == "premium"`.  
- **Check E** depends on `data_access == "personal"`.  
- **Check F** depends on `onsite_service == true`.  
- **Checks C/D** are not required when `settlement_channel == "direct"`.  

This skill is derived from the provided trajectory and adheres to the policy of using at most two public attributes per check. Unresolved cases (e.g., `settlement_channel == "platform"`) require further evidence.
