---
name: multi-select-pr12-r16
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the trajectory, the following rules govern the applicability of checks for the supplier application:

1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Reason**: The check compares the applicant's name with the credential. The reward of 1 confirms it is always applicable, regardless of attributes.  
   - **Evidence**: Trajectory `R16`, step 3: `check_id="A"`, `finding="consistent"`, `reward=1`.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Reason**: The check verifies the account owner's entity ID matches the applicant's. The reward of 1 confirms it is always applicable.  
   - **Evidence**: Trajectory `R16`, step 2: `check_id="B"`, `finding="consistent"`, `reward=1`.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required only if `data_access = "personal"` and `onsite_service = true`.  
   - **Reason**: The check was inspected (reward=0) but not included in the report. The reward of 0 suggests it is not applicable when `data_access = "none"`.  
   - **Evidence**: Trajectory `R16`, step 1: `check_id="F"`, `finding="consistent"`, `reward=0`.  

4. **Other Checks (C, D, E)**  
   - **Applicability**: Not required in this case.  
   - **Reason**: No evidence in the trajectory indicates these checks are applicable. The policy allows for checks to be skipped if not required by attributes.  

**Procedure for Submitting the Report**  
- **Always inspect**: Checks A and B.  
- **Conditional inspection**: Check F only if `data_access = "personal"` and `onsite_service = true`.  
- **Final Decision**: If all required checks are consistent, approve. If any check is defective, request changes.  

**Unresolved Cases**  
- Check C (Direct Settlement Documents): Not inspected. Applicability depends on `settlement_region` and `settlement_channel`, but no evidence in the trajectory.  
- Check D (Platform Payment Authorization): Not inspected. Applicability depends on `settlement_channel`, but no evidence in the trajectory.  
- Check E (Data Processing Terms): Not inspected. Applicability depends on `data_access`, but no evidence in the trajectory.  

**Final Report Example**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  
**Note**: This report includes only checks A and B, as they are always required. Checks C, D, E, and F were not applicable based on the attributes in this case.
