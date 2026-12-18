---
name: multi-select-pr12-r13
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

```markdown
# Provisional Skill: Supplier Application Check Applicability Rules

## Supported Rules
1. **Check A (Entity identity)**  
   - **Applicability**: Always required (no attributes tested in this case).  
   - **Observation**: Applied in trajectory R13 (step 4, reward 1). The applicant's name matched the credential.  
   - **Unresolved**: No evidence rules out its universality, but a single example cannot confirm an "always" rule.  

2. **Check B (Account ownership)**  
   - **Applicability**: Required if `onsite_service` is `true`.  
   - **Observation**: Applied in trajectory R13 (step 3, reward 1). The applicant's entity ID matched the account owner's.  
   - **Unresolved**: No evidence rules out applicability when `onsite_service` is `false`.  

3. **Check C (Direct settlement documents)**  
   - **Applicability**: Required if `settlement_channel` is `direct`.  
   - **Observation**: Applied in trajectory R13 (step 1, reward 1). Valid certificate and issuer verification were confirmed.  
   - **Unresolved**: No evidence rules out applicability for other `settlement_channel` values.  

4. **Check D (Platform payment authorization)**  
   - **Applicability**: Required if `settlement_channel` is `platform`.  
   - **Observation**: Not tested in this trajectory.  
   - **Unresolved**: No evidence confirms or denies its conditions.  

5. **Check E (Data processing terms)**  
   - **Applicability**: Required if `data_access` is `anonymous` or `personal`.  
   - **Observation**: Applied in trajectory R13 (step 2, reward 1). All required terms were present.  
   - **Unresolved**: No evidence rules out applicability when `data_access` is `none`.  

6. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required if `onsite_service` is `true`.  
   - **Observation**: Not tested in this trajectory.  
   - **Unresolved**: No evidence confirms or denies its conditions.  

## Key Distinguishing Evidence
- **Ruled Out**:  
  - Check D and F were not inspected in this case, so their applicability conditions remain untested.  
  - Check B and F are not required if `onsite_service` is `false`, but this has not been observed.  

- **Unresolved**:  
  - Check A’s universality (always required) cannot be confirmed without further data.  
  - Check D and F’s conditions depend on attributes not fully tested in this trajectory.  

## Procedure for New Applications
1. Inspect checks based on the above rules, prioritizing checks with confirmed conditions (e.g., Check C if `settlement_channel` is `direct`).  
2. Submit a report with all applicable checks, using findings and evidence IDs from successful inspections.  
3. If any check is defective, use `request_changes`; otherwise, approve.  
4. Complete all applicable checks regardless of defects.  

## Cited Observations
- **Trajectory R13**:  
  - Check A (step 4, reward 1), Check B (step 3, reward 1), Check C (step 1, reward 1), Check E (step 2, reward 1).  
- **Uninspected Checks**: D and F in this trajectory.  
``` 

This skill preserves alternative explanations and distinguishes untested possibilities (e.g., Check D) from ruled-out cases (e.g., Check B not required when `onsite_service` is `false`).
