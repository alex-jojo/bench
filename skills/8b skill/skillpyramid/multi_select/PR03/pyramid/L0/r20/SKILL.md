---
name: multi-select-pr03-r20
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity Identity)**  
   - **Applicable When**: `supplier_tier == "premium"`  
   - **Observation**: Applied in the trajectory (reward 1). The finding was "consistent" when the applicant's name matched the credential.  
   - **Unresolved**: No evidence for non-premium tiers.  

2. **Check B (Account Ownership)**  
   - **Applicable When**: `settlement_region == "domestic"` **and** `onsite_service == true`  
   - **Observation**: Applied in the trajectory (reward 1). The finding was "account_owner_mismatch" when entity IDs differed.  
   - **Unresolved**: No evidence for other combinations (e.g., domestic + false, overseas + true).  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable When**: `onsite_service == true`  
   - **Observation**: Applied in the trajectory (reward 1). The finding was "consistent" when staff credentials matched.  
   - **Unresolved**: No evidence for `onsite_service == false`.  

#### **Excluded Checks (Untested Possibilities)**  
- **Checks C, D, E**: No observations in the trajectory. Their applicability depends on other attribute combinations (e.g., `settlement_channel`, `data_access`, or `supplier_tier`).  

#### **Decision Logic**  
- **Approve** if all applicable checks have "consistent" findings.  
- **Request Changes** if any applicable check has a defect (e.g., "account_owner_mismatch" for Check B).  

#### **Key Constraints**  
- **Fixed Policy**: Each check depends on at most two public attributes.  
- **Material Validity**: Defective material (e.g., mismatched entity IDs) does not invalidate applicability.  
- **Unresolved Cases**: Rules for non-premium tiers, overseas settlements, or offsite services remain untested.  

#### **Example from Trajectory R20**  
- **Application**: `settlement_region = domestic`, `onsite_service = true`, `supplier_tier = premium`.  
- **Applied Checks**: A, B, F.  
- **Outcome**: `request_changes` due to Check B defect.  

#### **Citations**  
- **Check B Applicability**: Trajectory R20, Step 1 (reward 1).  
- **Check A Applicability**: Trajectory R20, Step 2 (reward 1).  
- **Check F Applicability**: Trajectory R20, Step 3 (reward 1).  

This skill is limited to the observed conditions and cannot generalize to untested scenarios. Further data is required to validate rules for other attribute combinations.
