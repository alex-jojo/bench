---
name: multi-select-pr05-r10
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
Based on the recorded trajectory (R10, step 4), the following rules are inferred for check applicability:  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required (untested possibility).  
  - **Evidence**: The check was successfully inspected (reward 1) with no conflicting attributes in the application.  
  - **Unresolved**: No attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly link to this check’s condition.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
  - **Evidence**: The check was applied (reward 1) with a direct settlement_channel.  
  - **Ruled out**: Not required if settlement_channel is "platform" (untested).  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service is true**.  
  - **Evidence**: The check was applied (reward 1) with onsite_service = true.  
  - **Ruled out**: Not required if onsite_service is false (untested).  

#### **Unconfirmed/Untested Possibilities**  
- **Check B (Account Ownership)**: Not inspected in this trajectory.  
- **Check D (Platform Payment Authorization)**: Not inspected; likely unrelated to settlement_channel = "direct".  
- **Check E (Data Processing Terms)**: Not inspected; data_access = "none" may exclude it (but untested).  

### Key Inference  
- **Check C and F** are tied to specific attributes (settlement_channel and onsite_service), respectively.  
- **Check A** is always required, but its condition is not tied to any attribute, making its universal applicability unverified.  
- **Other checks (B, D, E)** remain untested and cannot be generalized.  

### Submit Report Procedure  
1. **Inspect all checks** (A, C, F) based on the above rules.  
2. **Include findings** from successful inspections (e.g., "consistent" for A, C, F).  
3. **Decision**:  
   - **Approve** if all applicable checks pass.  
   - **Request changes** if any check fails (e.g., inconsistent evidence).  
4. **Do not omit checks** even if defects are found.  

### Cited Evidence  
- **R10, step 1**: Check A applied (reward 1).  
- **R10, step 2**: Check C applied (reward 1).  
- **R10, step 3**: Check F applied (reward 1).  
- **R10, step 4**: Report submitted with three checks (A, C, F).  

This skill reflects the observed conditions but preserves unresolved cases for further evidence.
