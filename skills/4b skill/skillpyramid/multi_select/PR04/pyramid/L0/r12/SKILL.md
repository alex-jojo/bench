---
name: multi-select-pr04-r12
description: |
  Skill: Determining Applicability of Supplier Checks Based on Attributes
---

### Skill: Determining Applicability of Supplier Checks Based on Attributes  

#### **Applicability Rules**  
1. **Check E (Data Processing Terms)**  
   - **Applicable if**: `data_access` is **personal** and `supplier_tier` is **premium**.  
   - **Evidence**: In the trajectory, `data_access` is "personal" and `supplier_tier` is "premium", and the check was successfully inspected (reward 1). The findings confirmed presence of purpose limitation, access control, and deletion terms.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Evidence**: The application has `onsite_service` set to **true**, and the check was inspected (reward 1). The finding revealed an invalid credential, but applicability depends solely on `onsite_service`.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if**: `settlement_channel` is **direct**.  
   - **Evidence**: The application has `settlement_channel` as **direct**, and the check was inspected (reward 1). The findings confirmed validity of the document.  

4. **Check A (Entity Identity)**  
   - **Applicable if**: `supplier_tier` is **premium** (or name matches credential).  
   - **Evidence**: The application has `supplier_tier` as **premium**, and the check was inspected (reward 1). The findings confirmed the applicant's name matched the credential.  

5. **Check B (Account Ownership)**  
   - **Applicable if**: `supplier_tier` is **premium** (or entity IDs match).  
   - **Evidence**: The application has `supplier_tier` as **premium**, and the check was inspected (reward 1). The findings confirmed matching entity IDs.  

#### **Unresolved Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Ruled Out**: Not applicable based on `settlement_channel` being **direct** (not platform), but this is not definitive. A single example cannot establish a general rule.  

#### **Alternative Explanations**  
- **Check E**: While `data_access` is "personal", the applicability could also depend on `settlement_region` (e.g., overseas), but this is not explicitly confirmed in the trajectory.  
- **Check F**: The invalid credential finding does not negate applicability; the check is still required if `onsite_service` is true.  

#### **Procedure for New Applications**  
1. For each check, evaluate the two relevant attributes (e.g., `data_access` and `supplier_tier` for Check E).  
2. Inspect checks in any order, ensuring all applicable checks are included in the report.  
3. Submit the report with findings and evidence IDs, using `request_changes` if any defect is found.  

#### **Citations**  
- Trajectory **R12**, Step 1: Check E applied with `data_access` = "personal" and `supplier_tier` = "premium".  
- Trajectory **R12**, Step 2: Check F applied with `onsite_service` = true.  
- Trajectory **R12**, Step 3: Check C applied with `settlement_channel` = "direct".  
- Trajectory **R12**, Step 4: Check A applied with `supplier_tier` = "premium".  
- Trajectory **R12**, Step 5: Check B applied with `supplier_tier` = "premium".  

This skill preserves the observed rules while acknowledging unresolved cases (e.g., Check D) and alternative explanations.
