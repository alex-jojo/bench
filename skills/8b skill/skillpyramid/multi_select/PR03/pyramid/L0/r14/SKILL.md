---
name: multi-select-pr03-r14
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R14**
1. **Check A (Entity Identity)**  
   - **Applicability Condition**: Always required.  
   - **Observation**: Inspected in step 1 with reward 1. The applicant's name (`S1`) matched the credential name (`S1`). No attribute dependency is explicitly observed, but the check was applied regardless of other attributes.  
   - **Unresolved**: Could depend on `supplier_tier` or `settlement_region`, but insufficient data to confirm.

2. **Check B (Account Ownership)**  
   - **Applicability Condition**: Always required.  
   - **Observation**: Inspected in step 3 with reward 1. The applicant's entity ID (`U1`) matched the account owner's entity ID (`U1`). No attribute dependency is explicitly observed.  
   - **Unresolved**: Could depend on `supplier_tier` or `data_access`, but insufficient data to confirm.

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability Condition**: Required if `onsite_service` is `true`.  
   - **Observation**: Inspected in step 2 with reward 1. `onsite_service` was `true`, and the staff credential was valid.  
   - **Unresolved**: Could also depend on `supplier_tier` or `settlement_channel`, but this rule aligns with the observed case.

#### **Inapplicable Checks in R14**
- **Check C (Direct Settlement Documents)**:  
  - **Observation**: Not inspected. First valid inspection reward was 0 (unobserved).  
  - **Untested Possibility**: May depend on `settlement_channel` (`direct`).  
  - **Evidence Rules Out**: No reward for first inspection in this trajectory.

- **Check D (Platform Payment Authorization)**:  
  - **Observation**: Not inspected. First valid inspection reward was 0 (unobserved).  
  - **Untested Possibility**: May depend on `settlement_channel` (`platform`) or `settlement_region` (`overseas`).  
  - **Evidence Rules Out**: No reward for first inspection in this trajectory.

- **Check E (Data Processing Terms)**:  
  - **Observation**: Not inspected. First valid inspection reward was 0 (unobserved).  
  - **Untested Possibility**: May depend on `data_access` (`none` or `personal`).  
  - **Evidence Rules Out**: No reward for first inspection in this trajectory.

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - Inspect checks **A**, **B**, and **F** if `onsite_service` is `true` (for **F**), and **A**, **B** are always required.  
   - Skip **C**, **D**, **E** unless additional attributes (e.g., `settlement_channel`, `data_access`) are observed.  

2. **Submit Report**:  
   - Include findings for all applicable checks.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

#### **Unresolved Cases**
- **Check C, D, E**: Rules depend on attributes not observed in this trajectory (e.g., `settlement_channel`, `data_access`). Further data is required to confirm dependencies.  
- **Check A, B**: Could depend on `supplier_tier` or other attributes, but no evidence is provided in this case.  

#### **Citation**
- **Trajectory R14**: Steps 1–4.  
- **Key Observations**:  
  - Check **A** and **B** were applied with reward 1, suggesting universal applicability.  
  - Check **F** was applied when `onsite_service` was `true`.  
  - Checks **C**, **D**, **E** were not inspected, and their applicability remains unresolved.  

This skill is provisional and requires further validation with additional trajectories to confirm dependencies.
