---
name: multi-select-pr12-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R13)**

1. **Check A (Entity identity)**  
   - **Required**: Always required.  
   - **Observation**: Applied successfully in this case (supplier name matched credential).  
   - **Unresolved**: No attributes explicitly tied to this check (e.g., name matching is not a public attribute). May depend on implicit data (e.g., credential validity).

2. **Check B (Account ownership)**  
   - **Required**: Always required.  
   - **Observation**: Applied successfully (applicant and account owner entity IDs matched).  
   - **Unresolved**: No attributes explicitly tied to this check. May depend on implicit data (e.g., entity ID verification).

3. **Check C (Direct settlement documents)**  
   - **Required**: When `settlement_channel` is **direct**.  
   - **Observation**: Applied successfully here (`settlement_channel: direct`).  
   - **Evidence**: Reward = 1 for first valid inspection.  
   - **Unresolved**: No evidence for `settlement_channel: platform` (check D not tested here).

4. **Check E (Data processing terms)**  
   - **Required**: When `data_access` is **anonymous** or **personal** (i.e., not **none**).  
   - **Observation**: Applied successfully here (`data_access: anonymous`).  
   - **Evidence**: Reward = 1 for first valid inspection.  
   - **Unresolved**: No evidence for `data_access: none` (check E not tested in that case).

5. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possibility**: Likely required when `settlement_channel` is **platform**.  
   - **Unresolved**: No evidence for this condition.  

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possibility**: May be required when `onsite_service` is **true** (as in this case).  
   - **Unresolved**: No evidence for this condition.  

---

#### **Procedure for Applying Rules**

1. **Inspect All Checks**:  
   - **Always inspect A, B, C, E** based on observed conditions.  
   - **Inspect D** if `settlement_channel: platform`.  
   - **Inspect F** if `onsite_service: true` (e.g., for premium tiers or specific scenarios).  

2. **Report Findings**:  
   - Include only checks with `finding: consistent` or `defective` (e.g., if material is invalid but check is applicable).  
   - Use `request_changes` if any applicable check has a defective finding.  

3. **Decision Logic**:  
   - **Approve** only if all applicable checks are consistent.  

---

#### **Unresolved Cases**  
- **Check D**: No evidence for `settlement_channel: platform` (trajectory R13 used `direct`).  
- **Check F**: No evidence for `onsite_service: true` (trajectory R13 used `true` but check not inspected).  
- **Check A/B**: No attributes explicitly tied to these checks (may depend on implicit data).  

---

#### **Citations**  
- **Trajectory R13**:  
  - Check C: `settlement_channel: direct` → reward = 1 (step 1).  
  - Check E: `data_access: anonymous` → reward = 1 (step 2).  
  - Check A/B: Applied successfully (steps 4–3).  

**Note**: A single trajectory cannot establish universal rules. Further testing is needed for untested checks (D, F) and unresolved conditions (e.g., `data_access: none`, `settlement_channel: platform`).
