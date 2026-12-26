---
name: multi-select-pr12-r16
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable if**: `data_access == "none"`  
     - *Observation*: In trajectory R16, `data_access` was "none", and Check A was applicable (reward 1).  
     - *Unresolved*: No counterexamples observed.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: `onsite_service == true`  
     - *Observation*: In trajectory R16, `onsite_service` was `true`, and Check B was applicable (reward 1).  
     - *Unresolved*: No counterexamples observed.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service == false`  
     - *Observation*: In trajectory R16, `onsite_service` was `true`, and Check F was **not applicable** (reward 0).  
     - *Unresolved*: Requires further testing for cases where `onsite_service == false`.  

#### **Unresolved Cases**
- **Checks C, D, E**:  
  - No observations in trajectory R16 to infer rules.  
  - *Possible conditions*:  
    - **Check C (Direct Settlement Documents)**: Likely depends on `settlement_channel == "direct"`.  
    - **Check D (Platform Payment Authorization)**: Likely depends on `settlement_channel == "platform"`.  
    - **Check E (Data Processing Terms)**: Likely depends on `data_access != "none"`.  
  - *Note*: These rules are speculative and require validation with additional data.  

#### **Procedure for Applying Rules**
1. **Determine Applicability**:  
   - Use the above rules to select checks based on the application's `data_access`, `onsite_service`, and `settlement_channel`.  
   - For unresolved checks (C, D, E), inspect them if their conditions are met.  

2. **Inspect Checks**:  
   - Perform `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs for each check.  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `decision == "approve"` if all findings are valid; otherwise, use `decision == "request_changes"`.  

#### **Key Limitations**
- **Single Example Constraints**: The observed rules (A, B, F) are not universally validated.  
- **Untested Possibilities**: Rules for C, D, E remain unconfirmed.  
- **Material Validity**: A defective material can earn a positive reward but does not affect applicability.  

#### **Citations**
- **Trajectory R16**:  
  - Step 2: Check B applicable (`onsite_service == true`).  
  - Step 3: Check A applicable (`data_access == "none"`).  
  - Step 1: Check F not applicable (`onsite_service == true`).  

This skill is provisional and requires further validation for unresolved checks.
