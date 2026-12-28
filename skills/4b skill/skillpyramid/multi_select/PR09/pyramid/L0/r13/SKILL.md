---
name: multi-select-pr09-r13
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Applies when the applicant's name matches the credential's name.  
- **Evidence**: In the trajectory, check A was successfully inspected (reward 1) with consistent findings (applicant name "S1" matches credential name "S1").  
- **Unresolved**: The public attributes do not include the applicant's name, but the check's applicability is tied to this match.  

#### **Check B: Account Ownership**  
- **Applicability**: Applies when the account owner's entity ID matches the applicant's entity ID.  
- **Evidence**: In the trajectory, check B was successfully inspected (reward 1) with consistent findings (entity IDs "U1" for both applicant and account owner).  

#### **Check E: Data Processing Terms**  
- **Applicability**: **Rules out** when `data_access` is "none".  
- **Evidence**: In the trajectory, check E was inspected (reward 0) despite terms being present. The application has `data_access: "none"`, which likely invalidates the check.  

#### **Untested Possibilities**  
- **Checks C (Direct Settlement Documents), D (Platform Payment Authorization), F (Onsite Staff Credentials)**: Not inspected in this trajectory. Their applicability depends on attributes like `settlement_region`, `settlement_channel`, `onsite_service`, or `supplier_tier`, but no evidence is available.  

#### **Policy Notes**  
- **Check A** and **Check B** are always required when the applicant's name and entity ID match, respectively.  
- **Check E** is not applicable when `data_access` is "none", but may apply for other access levels (e.g., "anonymous" or "personal").  
- **Unresolved Cases**: The applicability of checks C, D, F depends on unobserved attributes and requires further testing.  

### Skill Output  
```markdown
## Supplier Review Check Applicability Rules  
### Check A (Entity Identity)  
- **Applies**: When the applicant's name matches the credential's name.  
- **Evidence**: Trajectory R13 (step 3) confirmed consistency for "S1" in both applicant and credential.  

### Check B (Account Ownership)  
- **Applies**: When the account owner's entity ID matches the applicant's.  
- **Evidence**: Trajectory R13 (step 1) confirmed consistency for entity ID "U1".  

### Check E (Data Processing Terms)  
- **Rules out**: When `data_access` is "none".  
- **Evidence**: Trajectory R13 (step 2) showed `data_access: "none"` with a reward of 0, indicating inapplicability.  

### Untested Checks  
- **Checks C, D, F**: No evidence in this trajectory. Their applicability depends on attributes like `settlement_region`, `settlement_channel`, `onsite_service`, or `supplier_tier`.  
```
