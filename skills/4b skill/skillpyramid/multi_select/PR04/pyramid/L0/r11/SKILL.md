---
name: multi-select-pr04-r11
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  

#### **Check A: Entity Identity**  
- **Applicability**: Applies when the **supplier's name** matches the **credential name** (i.e., `supplier_name == credential_name`).  
- **Evidence**: Trajectory `R11`, step 3: `applicant_name` and `credential_name` were both `S1`, resulting in a `consistent` finding.  
- **Unresolved**: No evidence for cases where names differ.  

#### **Check B: Account Ownership**  
- **Applicability**: Applies when the **applicant's entity ID** matches the **account owner's entity ID** (i.e., `applicant_entity_id == account_owner_entity_id`).  
- **Evidence**: Trajectory `R11`, step 1: Both IDs were `U1`, leading to a `consistent` finding.  
- **Unresolved**: No evidence for mismatches.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Applies when **onsite_service** is `true`.  
- **Evidence**: Trajectory `R11`, step 2: `onsite_service` was `true`, and the check was performed, resulting in an `onsite_qualification_invalid` finding.  
- **Unresolved**: No evidence for `onsite_service` being `false`.  

---

### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - **Check C (Direct Settlement Documents)**: Depends on `settlement_region` and `settlement_channel`, but no evidence in this trajectory.  
  - **Check D (Platform Payment Authorization)**: Depends on `settlement_channel`, but no evidence here.  
  - **Check E (Data Processing Terms)**: Depends on `data_access`, but `data_access` is `none` in this case.  

- **Ruled-Out**:  
  - **Check C** is not required if `settlement_region` is `domestic` and `settlement_channel` is `platform` (as in this case). However, this is not a definitive rule due to limited evidence.  
  - **Check E** may not apply if `data_access` is `none`, but this is not a universal rule (e.g., `data_access` could be `anonymous` in other cases).  

---

### **Procedure for Applying Rules**  
1. **Check A**: Compare `supplier_name` and `credential_name`.  
2. **Check B**: Compare `applicant_entity_id` and `account_owner_entity_id`.  
3. **Check F**: If `onsite_service` is `true`, perform the check.  
4. **Other Checks (C, D, E)**: Require additional evidence from trajectories with different attributes (e.g., `settlement_region` = `overseas`, `data_access` = `personal`).  

**Note**: All checks are independent and must be inspected even if defects are found. Final decision is `approve` if all checks are consistent; `request_changes` if any finding is defective.  

**Cited Trajectory**: R11 (steps 1–4).  
**Unresolved Cases**: Checks C, D, E require further evidence.
