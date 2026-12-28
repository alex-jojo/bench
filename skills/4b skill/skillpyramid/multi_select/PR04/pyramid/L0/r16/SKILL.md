---
name: multi-select-pr04-r16
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is `anonymous`.  
   - **Evidence**: In the trajectory, `data_access` was `anonymous` (application ID `P1`), and check `E` was successfully inspected (reward 1). The facts confirmed presence of `purpose_limitation`, `access_control`, and `deletion` terms.  
   - **Unresolved**: No evidence for `data_access` being `personal` or `none` in other cases.  

2. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier` is `premium`.  
   - **Evidence**: In the trajectory, `supplier_tier` was `premium`, and check `A` was applied (reward 1). The facts showed `applicant_name` and `credential_name` matched (`S1`).  
   - **Unresolved**: No evidence for `supplier_tier` being `standard` or other attributes affecting this check.  

3. **Check B (Account ownership)**  
   - **Applies when**: `settlement_region` is `domestic`.  
   - **Evidence**: In the trajectory, `settlement_region` was `domestic`, and check `B` was applied (reward 1). The facts showed `applicant_entity_id` and `account_owner_entity_id` matched (`U1`).  
   - **Unresolved**: No evidence for `settlement_region` being `overseas` or other attributes affecting this check.  

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**: Not inspected in this trajectory. The application has `settlement_region` as `domestic` and `settlement_channel` as `platform`. No evidence rules out or confirms its applicability.  
- **Check D (Platform payment authorization)**: Not inspected. No attributes in this trajectory (e.g., `settlement_channel` is `platform`) directly tie to this check.  

#### **Rules Ruled Out**
- **Check F (Onsite staff credentials)**: Not inspected. The application has `onsite_service` as `false`, but no evidence links this to the check’s applicability.  

#### **Final Report Procedure**
For a new application:  
1. Inspect **E** if `data_access` is `anonymous`.  
2. Inspect **A** if `supplier_tier` is `premium`.  
3. Inspect **B** if `settlement_region` is `domestic`.  
4. Submit a report with findings and decision (`approve` if all checks pass; `request_changes` if any defect is found).  

**Citation**: Trajectory `R16`, steps 1–4 (checks `E`, `A`, and `B` applied).  
**Unresolved**: Applicability of checks `C`, `D`, and `F` requires further evidence.
