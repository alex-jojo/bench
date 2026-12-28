---
name: multi-select-pr07-r05
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Conditions**
Based on the trajectory for application **P1** (supplier **S1**), the following rules are inferred for check applicability:

1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is **anonymous** or **personal**.  
   - **Observation**: Applied in this case (data_access = anonymous).  
   - **Finding**: Consistent (applicant name matches credential).  
   - **Evidence**: `V1`.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `data_access` is **anonymous**.  
   - **Observation**: Applied in this case (data_access = anonymous).  
   - **Finding**: Account owner mismatch (applicant entity ID ≠ account owner entity ID).  
   - **Evidence**: `V4`.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in this case (settlement_channel = platform).  
   - **Finding**: Consistent (authorized entity matches, signature verified).  
   - **Evidence**: `V2`.  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **anonymous**.  
   - **Observation**: Applied in this case (data_access = anonymous).  
   - **Finding**: Consistent (purpose limitation, access control, deletion terms present).  
   - **Evidence**: `V3`.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested**: No evidence from this trajectory.  
   - **Possibility**: May depend on `settlement_region` (overseas) or `settlement_channel` (platform).  

6. **Check F (Onsite Staff Credentials)**  
   - **Untested**: No evidence from this trajectory.  
   - **Possibility**: May depend on `onsite_service` (false) or `supplier_tier` (standard).  

---

#### **Unresolved Cases**
- **Check C** and **Check F** were not inspected in this trajectory. Their applicability depends on unobserved attributes (e.g., `settlement_region`, `onsite_service`, or `supplier_tier`).  
- **Check B** and **Check E** are both triggered by `data_access = anonymous`, but their distinct findings (ownership mismatch vs. terms presence) suggest they are separate checks with overlapping conditions.  

---

#### **Policy Inference**
- **Always Required**: Checks **A**, **D**, and **E** are applied in this case, but their applicability is tied to specific attributes (e.g., `settlement_channel`, `data_access`).  
- **Conditionally Required**: Checks **B** and **E** are triggered by `data_access = anonymous`, but **B** is a defect (mismatch) while **E** is valid (terms present).  
- **Unverified**: Checks **C** and **F** remain untested and require further evidence.  

---

#### **Procedure for New Applications**
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks** based on the five public attributes:  
   - **Check A**: If `data_access` is **anonymous** or **personal**.  
   - **Check B**: If `data_access` is **anonymous**.  
   - **Check D**: If `settlement_channel` is **platform**.  
   - **Check E**: If `data_access` is **anonymous**.  
   - **Check C/F**: If `settlement_region`, `settlement_channel`, or `onsite_service` meet specific criteria (untested).  
3. **Submit report** with findings and evidence IDs. Use `request_changes` if any check fails.  

**Example**: For a new application with `settlement_channel = platform`, `data_access = anonymous`, and `onsite_service = false`, **Checks A, B, D, E** would be applied. If `data_access = personal`, **Check A** remains applicable.  

**Note**: This skill is provisional and may require updates with additional trajectories.
