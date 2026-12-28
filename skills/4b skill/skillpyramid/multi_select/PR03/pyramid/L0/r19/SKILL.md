---
name: multi-select-pr03-r19
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

**Applicable Checks and Conditions**  
Based on the recorded trajectory (R19), the following checks are determined to apply under specific conditions, while others are ruled out or untested:

1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected and found consistent (reward 1).  
   - **Evidence**: No attribute directly influences this check, but it is consistently applicable in this case.  

2. **Check B (Account Ownership)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected and found "account_owner_mismatch" (reward 1).  
   - **Evidence**: No attribute directly influences this check, but it is consistently applicable in this case.  

3. **Check E (Data Processing Terms)**  
   - **Condition**: Required when `data_access` is **personal**.  
   - **Observation**: Inspected and found consistent (reward 1).  
   - **Evidence**: The application’s `data_access` is "personal," aligning with the check’s applicability.  

4. **Untested/Unapplicable Checks**  
   - **Check C (Direct Settlement Documents)**:  
     - **Condition**: Not applicable.  
     - **Observation**: Inspected but found consistent (reward 0).  
     - **Evidence**: The application’s `settlement_channel` is "direct," but the check is not required here.  
   - **Check D (Platform Payment Authorization)**:  
     - **Condition**: Not applicable.  
     - **Observation**: Inspected but found consistent (reward 0).  
     - **Evidence**: The application’s `settlement_channel` is "direct," so platform payment is not required.  
   - **Check F (Onsite Staff Credentials)**:  
     - **Condition**: Not applicable.  
     - **Observation**: Inspected but found consistent (reward 0).  
     - **Evidence**: The application’s `onsite_service` is "false," so onsite staff verification is not required.  

**Key Inferences**  
- **Always Required**: Checks A and B are consistently applicable regardless of attributes.  
- **Attribute-Dependent**: Check E is required when `data_access` is "personal."  
- **Untested Possibilities**: Checks C, D, and F are not required under the current attributes but may apply in other scenarios (e.g., `settlement_channel` = "platform" for C/D, `onsite_service` = "true" for F).  

**Procedure for Application**  
1. **Inspect All Checks**:  
   - **A, B, E** are always required.  
   - **C, D, F** are conditionally required based on attributes.  
2. **Submit Report**:  
   - Include findings for all applicable checks (A, B, E).  
   - Use `request_changes` if any finding is defective (e.g., "account_owner_mismatch" in B).  
   - Final decision: **Approve** if all checks are consistent; **Request Changes** if defects are found.  

**Unresolved Cases**  
- The applicability of checks C, D, and F depends on unobserved attributes (e.g., `settlement_channel` = "platform" or `onsite_service` = "true").  
- The policy for checks not inspected in this trajectory (e.g., `settlement_region` or `supplier_tier`) remains untested.  

**Skill Output**  
```markdown
# Supplier Application Check Applicability Rules

## Applicable Checks
- **A (Entity Identity)**: Always required.  
- **B (Account Ownership)**: Always required.  
- **E (Data Processing Terms)**: Required when `data_access` is "personal".  

## Unapplicable Checks
- **C (Direct Settlement Documents)**: Not applicable when `settlement_channel` is "direct".  
- **D (Platform Payment Authorization)**: Not applicable when `settlement_channel` is "direct".  
- **F (Onsite Staff Credentials)**: Not applicable when `onsite_service` is "false".  

## Procedure
1. **Inspect**: Apply checks A, B, E always.  
2. **Submit**: Include findings for all applicable checks. Use `request_changes` if defects are found.  
3. **Decision**: Approve if all checks are consistent; Request Changes if defects are found.  

## Notes
- Untested conditions (e.g., `settlement_region`, `supplier_tier`) may influence other checks.  
- Check C, D, F may apply in different attribute scenarios (e.g., `settlement_channel` = "platform", `onsite_service` = "true").  
```
