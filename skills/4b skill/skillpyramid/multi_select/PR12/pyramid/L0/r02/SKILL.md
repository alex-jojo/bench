---
name: multi-select-pr12-r02
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
  - **Evidence**: The check was successfully inspected (reward 1) with a consistent finding, indicating it is universally applicable regardless of attributes.  
  - **Untested Possibility**: Could be conditional on other attributes (e.g., supplier tier), but the trajectory does not provide evidence to rule this out.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
  - **Evidence**: The check was applied (reward 1) with a consistent finding. No attributes directly influence this check, but its applicability is confirmed in this case.  
  - **Untested Possibility**: May depend on supplier tier or other factors, but no evidence contradicts its universal requirement.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
  - **Evidence**: The check was applied (reward 1) because the application’s **settlement_channel is "direct"**.  
  - **Ruled Out**: Not required when **settlement_channel is "platform"** (untested in this trajectory).  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Never required.  
  - **Evidence**: The check was inspected (reward 0), indicating it is not applicable. The application’s **settlement_channel is "direct"**, which excludes this check.  
  - **Untested Possibility**: Could be required if **settlement_channel is "platform"**, but this case does not test that condition.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is not "none"** (i.e., "anonymous" or "personal").  
  - **Evidence**: The check was applied (reward 1) because the application’s **data_access is "anonymous"**.  
  - **Ruled Out**: Not required when **data_access is "none"** (untested in this trajectory).  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is "true"**.  
  - **Evidence**: The check was applied (reward 1) because the application’s **onsite_service is "true"**.  
  - **Untested Possibility**: Could be conditional on other attributes (e.g., supplier tier), but no evidence contradicts its applicability here.  

---

### **Procedure for Applying Rules**  
1. **Check A/B**: Always apply.  
2. **Check C**: Apply if **settlement_channel is "direct"**.  
3. **Check D**: Do not apply (always excluded).  
4. **Check E**: Apply if **data_access is not "none"**.  
5. **Check F**: Apply if **onsite_service is "true"**.  

### **Report Submission**  
- **Include**: Checks A, B, C, E, F (as applicable).  
- **Decision**:  
  - **Approve** if all findings are consistent.  
  - **Request Changes** if any finding is defective (e.g., Check F’s "onsite_qualification_invalid").  
- **Evidence**: Use the observed `evidence_id` from each check’s first valid inspection.  

### **Unresolved Cases**  
- **Check A/B**: No evidence to confirm or deny dependency on attributes (e.g., supplier tier).  
- **Check D**: Excluded due to reward 0, but untested in scenarios where **settlement_channel is "platform"**.  
- **Check E/F**: Potential dependency on supplier tier not tested in this trajectory.  

This skill is grounded in the trajectory’s observations and aligns with the policy that checks depend on at most two attributes.
