---
name: multi-select-pr07-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R08**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R08, the application had `settlement_channel: platform`, and the first inspection of check D received a reward of **1** (indicating applicability). The evidence confirmed consistent authorization.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region` or `supplier_tier`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R08, `onsite_service: false`, and the first inspection of check F received a reward of **0** (indicating inapplicability). The finding (`onsite_qualification_invalid`) was irrelevant due to the attribute mismatch.  
   - **Unresolved**: No evidence for other conditions (e.g., `data_access` or `supplier_tier`).

3. **Checks A, B, C, E**  
   - **Unresolved**: No conclusive evidence from this trajectory.  
     - **Check A (Entity identity)**: Inspected with reward **1**, but no attributes (e.g., `supplier_name` or `credential_name`) are part of the public attributes.  
     - **Check B (Account ownership)**: Inspected with reward **1**, but no public attributes (e.g., `account_owner_entity_id`) are defined.  
     - **Check C (Direct settlement documents)**: Not inspected in this trajectory.  
     - **Check E (Data processing terms)**: Not inspected in this trajectory.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Use **check D** if `settlement_channel` is **platform**.  
   - Use **check F** if `onsite_service` is **true**.  
   - For **checks A, B, C, E**, no attribute-based rules are confirmed; further data is required.  

2. **Submit report**:  
   - Include only checks that were **successfully inspected** (with evidence IDs and findings).  
   - If any applicable check has a **defective finding** (e.g., `onsite_qualification_invalid`), submit `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency is confirmed. Their applicability may be **always required** or tied to unobserved attributes (e.g., `supplier_name`, `account_owner_entity_id`).  
- **Checks C and E**: Not tested in this trajectory. Their conditions depend on `settlement_channel: direct` or `data_access: personal/anonymous`, but this remains unverified.  

---

#### **Citations**
- **Trajectory R08**:  
  - Step 1: Check D applied (`settlement_channel: platform`, reward **1**).  
  - Step 4: Check F did not apply (`onsite_service: false`, reward **0**).  
  - Steps 2–3: Checks A and B applied (reward **1**), but no attribute dependency inferred.
