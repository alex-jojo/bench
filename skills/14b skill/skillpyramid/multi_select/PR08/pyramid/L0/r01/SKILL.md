---
name: multi-select-pr08-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Confirmed by Observations)**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In trajectory R01, `settlement_channel` was `"direct"` and the check was rewarded `1` (applies). The finding was `direct_settlement_material_invalid`, confirming the check was required and inspected.  
   - **Evidence**: `observation.reward == 1` for step 3 (check C).

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In trajectory R01, `data_access` was `"personal"` and the check was rewarded `1` (applies). The finding was `consistent`, confirming the check was required.  
   - **Evidence**: `observation.reward == 1` for step 6 (check E).

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In trajectory R01, `onsite_service` was `false` and the check was rewarded `0` (does not apply). The finding was `consistent`, but the reward indicates the check was not required.  
   - **Evidence**: `observation.reward == 0` for step 1 (check F).

---

#### **Unresolved Applicability (Need More Data)**
1. **Check A (Entity identity)**  
   - **Observation**: Rewarded `1` in trajectory R01 (applies), but no public attribute (e.g., `supplier_name`) was explicitly tied to the check. The check compared `applicant_name` and `credential_name`, which are not part of the public attributes.  
   - **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` (which was `"premium"` in this case).  

2. **Check B (Account ownership)**  
   - **Observation**: Rewarded `1` in trajectory R01 (applies), but the check compared `applicant_entity_id` and `account_owner_entity_id`, which are not public attributes.  
   - **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` or `settlement_region`.

3. **Check D (Platform payment authorization)**  
   - **Observation**: Rewarded `0` in trajectory R01 (does not apply), as `settlement_channel` was `"direct"`.  
   - **Confirmed**: The check likely applies only when `settlement_channel == "platform"`.  
   - **Evidence**: `observation.reward == 0` for step 5 (check D).

---

#### **Untested Possibilities**
- **Check A and B**: Could be always required or conditionally required based on attributes like `supplier_tier`. No evidence yet rules out these possibilities.  
- **Check D**: Confirmed to not apply for `settlement_channel == "direct"`, but untested for `settlement_channel == "platform"`.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Run **Check C** if `settlement_channel == "direct"`.  
   - Run **Check E** if `data_access == "personal"`.  
   - Run **Check F** if `onsite_service == true`.  
   - Run **Check D** if `settlement_channel == "platform"`.  

2. **Handle unresolved checks (A, B)**:  
   - Inspect **Check A** and **Check B** for all applications, as their applicability is not yet tied to public attributes.  

3. **Submit report**:  
   - Include all checks with findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any required check (e.g., C, E) has a defective finding (e.g., `direct_settlement_material_invalid`).  

---

#### **Key Citations**
- **Check C**: Trajectory R01, step 3 (`observation.reward == 1`).  
- **Check E**: Trajectory R01, step 6 (`observation.reward == 1`).  
- **Check F**: Trajectory R01, step 1 (`observation.reward == 0`).  
- **Check D**: Trajectory R01, step 5 (`observation.reward == 0`).  

**Note**: A single example cannot establish always/never rules for A or B. Further data is needed to resolve their conditions.
