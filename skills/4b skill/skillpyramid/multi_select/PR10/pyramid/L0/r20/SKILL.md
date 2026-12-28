---
name: multi-select-pr10-r20
description: |
  Provisional Skill: Applicability Rules for Supplier Checks
---

### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the recorded trajectory (R20, step 4), the following rules are inferred for check applicability:  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward=1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute directly ties to this check’s condition, but the policy requires it to be always applied.  

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward=1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute directly ties to this check’s condition, but the policy requires it to be always applied.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service = true**.  
- **Evidence**: The check was successfully inspected (reward=1) and found consistent. The supplier’s **onsite_service = true** (attribute) triggered this check.  
- **Untested Possibility**: If **onsite_service = false**, this check may not apply, but no evidence exists for this case.  

#### **Other Checks (C, D, E)**  
- **Untested**: No evidence from this trajectory to determine applicability for checks C, D, or E.  
- **Possible Rules**:  
  - **Check C (Direct Settlement Documents)**: May depend on **settlement_region** (overseas) and **settlement_channel** (platform).  
  - **Check D (Platform Payment Authorization)**: May depend on **settlement_channel** (platform).  
  - **Check E (Data Processing Terms)**: May depend on **data_access** (none, anonymous, or personal).  

### Key Distinguishments  
- **Tested Rule**: Check F is required when **onsite_service = true**.  
- **Rules Out**: Checks A and B are always required, regardless of attributes.  
- **Unresolved**: No evidence to confirm applicability for checks C, D, E.  

### Report Procedure  
For a new application:  
1. Inspect **A, B, F** regardless of attributes.  
2. If **onsite_service = true**, inspect **F**.  
3. For other checks (C, D, E), infer based on attributes (e.g., **settlement_region**, **settlement_channel**, **data_access**).  
4. Submit a report with findings and decisions, ensuring all applicable checks are included.  

### Cited Evidence  
- **Trajectory R20**: Checks A, B, F were applied and found consistent.  
- **Attributes**: onsite_service = true, settlement_region = overseas, settlement_channel = platform, data_access = none.  

This skill is provisional and requires further evidence to confirm rules for checks C, D, and E.
