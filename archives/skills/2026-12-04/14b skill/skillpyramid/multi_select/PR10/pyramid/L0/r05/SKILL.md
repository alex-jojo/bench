---
name: multi-select-pr10-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R05)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R05, `onsite_service: true` triggered inspection of Check F, which found "consistent" evidence (`evidence_id: V1`).  
   - **Unresolved**: No data on whether `supplier_tier` (premium) affects this check.  

2. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R05, `settlement_channel: platform` likely requires this check, though it was **not inspected** in this trajectory.  
   - **Unresolved**: No evidence of inspection or reward for Check D in R05.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Not inspected in R05 (`settlement_channel: platform`), so no evidence of applicability here.  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Not inspected in R05 (`data_access: anonymous`), so no evidence of applicability here.  

5. **Check A (Entity Identity)**  
   - **Observation**: Applied in R05 with `supplier_name` matching `credential_name` (`S1`).  
   - **Unresolved**: No attributes (e.g., `data_access`, `supplier_tier`) explicitly tied to this check. May be **always required** or depend on unobserved conditions.  

6. **Check B (Account Ownership)**  
   - **Observation**: Applied in R05 with `applicant_entity_id` mismatched to `account_owner_entity_id` (`U1` vs. `U2`).  
   - **Unresolved**: No attributes (e.g., `supplier_tier`, `settlement_region`) explicitly tied to this check. May be **always required** or depend on unobserved conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - Use `inspect` for:  
     - **Check F** if `onsite_service: true`.  
     - **Check D** if `settlement_channel: platform`.  
     - **Check C** if `settlement_channel: direct`.  
     - **Check E** if `data_access: personal`.  
   - **Checks A and B** are applied **always** (based on R05), but this may require further validation.  

2. **Report Findings**:  
   - Include only checks with `reward: 1` or `reward: 0` (defective material).  
   - Use `submit_report` with:  
     - `decision: request_changes` if any check has a defective finding (e.g., `account_owner_mismatch`).  
     - `decision: approve` if all applicable checks are consistent.  

3. **Unresolved Cases**:  
   - **Checks A and B**: No attribute-based rule inferred. May require additional data to confirm if they are always required or depend on other attributes.  
   - **Check D**: Not inspected in R05, but inferred to apply when `settlement_channel: platform`.  

---

#### **Citations**
- **Check F**: R05, step 1 (`onsite_service: true`, reward: 1).  
- **Check A**: R05, step 2 (`supplier_name: S1`, reward: 1).  
- **Check B**: R05, step 3 (`applicant_entity_id: U1` vs. `account_owner_entity_id: U2`, reward: 1).  
- **Check D**: Not inspected in R05, but inferred from `settlement_channel: platform`.  

**Note**: A single trajectory cannot confirm always/never rules. Repeated inspections or additional data are needed for Checks A, B, C, and E.
