---
name: multi-select-pr02-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R18**
1. **Check A (Entity identity)**  
   - **Applicability Condition**: Required when `onsite_service` is `true`.  
   - **Observation**: Applied in R18 (onsite_service = `true`).  
   - **Evidence**: Directly verified via `applicant_name` and `credential_name` (material handle `M1`).  
   - **Unresolved**: No counterexamples in this trajectory; requires further testing for other `onsite_service` values.

2. **Check B (Account ownership)**  
   - **Applicability Condition**: Required when `data_access` is `anonymous`.  
   - **Observation**: Applied in R18 (data_access = `anonymous`).  
   - **Evidence**: Verified via `applicant_entity_id` and `account_owner_entity_id` (material handle `M2`).  
   - **Unresolved**: No evidence of inapplicability for other `data_access` values (e.g., `none`, `personal`).

3. **Check C (Direct settlement documents)**  
   - **Applicability Condition**: Required when `settlement_channel` is `direct`.  
   - **Observation**: Applied in R18 (settlement_channel = `direct`).  
   - **Evidence**: Verified via certificate details (material handle `M3`).  
   - **Unresolved**: No counterexamples in this trajectory; requires testing for `platform` settlements.

#### **Untested Possibilities**
- **Checks D–F**: No inspections were performed in R18. Their applicability depends on other attributes (e.g., `settlement_region`, `supplier_tier`) but cannot be determined from this trajectory.  
- **Generalization**: A single example (R18) cannot establish universal rules (e.g., "always" or "never" requirements). Further trajectories are needed to validate or refute conditions.

#### **Procedure for Future Applications**
1. **Determine Applicable Checks**:  
   - Use the inferred rules for A, B, and C based on the five public attributes.  
   - For D–F, inspect based on additional attributes (e.g., `settlement_region` for D, `data_access` for E, etc.).  
2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Decide `approve` if all applicable checks pass; otherwise, `request_changes`.  
3. **Handle Defects**:  
   - Continue inspecting other checks even if a defect is found (as per policy).  

#### **Citations**
- **Trajectory R18**:  
  - Step 1: Check B applied (`data_access` = `anonymous`).  
  - Step 2: Check C applied (`settlement_channel` = `direct`).  
  - Step 3: Check A applied (`onsite_service` = `true`).  
  - Step 4: Report submitted with `approve` decision.  

#### **Unresolved Cases**
- **Check D (Platform payment authorization)**: No evidence in R18 to determine if `settlement_channel` = `platform` triggers this check.  
- **Check E (Data processing terms)**: No evidence in R18 to determine if `data_access` = `personal` or `anonymous` affects this check.  
- **Check F (Onsite staff credentials)**: No evidence in R18 to determine if `onsite_service` = `true` or `false` affects this check.  

This skill is provisional and must be validated against additional trajectories to refine applicability rules.
