---
name: multi-select-pr01-r20
description: |
  Skill: Determining Applicability of Supplier Review Checks Based on Public Attributes
---

### Skill: Determining Applicability of Supplier Review Checks Based on Public Attributes  

#### **Supported Rules**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was applied (inspected) in the trajectory (step 2) and found consistent. The reward was 1, indicating it applies.  
   - **Attributes**: Not explicitly tied to public attributes in this case, but the check was applied regardless of attributes.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was applied (step 1) and found consistent. The reward was 1, confirming applicability.  
   - **Attributes**: Not explicitly tied to public attributes in this case.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service` is `true`.  
   - **Evidence**: The check was applied (step 3) and found invalid (`onsite_qualification_invalid`). The reward was 1, confirming applicability.  
   - **Attributes**: Depends on `onsite_service` (true) and `data_access` (anonymous).  

4. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Unresolved.  
   - **Evidence**: Not inspected in the trajectory. The check’s applicability depends on `settlement_region` (domestic) and `settlement_channel` (platform), but no evidence from this case confirms or rules it out.  

5. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Unresolved.  
   - **Evidence**: Not inspected in the trajectory. The check’s applicability depends on `settlement_channel` (platform) and `data_access` (anonymous), but no evidence from this case confirms or rules it out.  

6. **Check E (Data Processing Terms)**  
   - **Applicability**: Unresolved.  
   - **Evidence**: Not inspected in the trajectory. The check’s applicability depends on `data_access` (anonymous) and `supplier_tier` (premium), but no evidence from this case confirms or rules it out.  

---

#### **Unresolved Cases**  
- **Checks C, D, E**: No evidence from this trajectory to determine their applicability. They may depend on combinations of `settlement_region`, `settlement_channel`, `data_access`, or `supplier_tier`, but the trajectory does not test them.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always apply. Verify applicant name matches credential.  
2. **Check B**: Always apply. Verify account owner entity ID matches applicant’s.  
3. **Check F**: Apply if `onsite_service` is `true`. Validate staff credentials and employer details.  
4. **Checks C, D, E**: Apply only if their attributes (e.g., `settlement_region`, `settlement_channel`, `data_access`, `supplier_tier`) are explicitly required by policy, but no evidence from this case confirms their applicability.  

---

#### **Final Report Submission**  
- **Include**: Checks A, B, and F (applied in this case).  
- **Decision**: `request_changes` if any check finds a defect (e.g., Check F’s invalid qualification).  
- **Exclusions**: Do not include untested checks (C, D, E) unless their attributes are confirmed by policy.  

**Cited Trajectory**: R20 (steps 1–4).  
**Unresolved**: Applicability of Checks C, D, E requires further evidence.
