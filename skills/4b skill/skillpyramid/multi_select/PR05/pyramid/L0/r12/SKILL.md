---
name: multi-select-pr05-r12
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observations**: The check was successfully inspected (reward 1) and found consistent. The supplier's name (`S1`) matched the credential's name.  
- **Rule**: Applies when the applicant's name matches the credential's name.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Observations**: The check was successfully inspected (reward 1) and found consistent. The applicant's entity ID (`U1`) matched the account owner's entity ID.  
- **Rule**: Applies when the applicant's entity ID matches the account owner's entity ID.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: **Not required** when `settlement_channel` is **platform**.  
- **Observations**: The check was inspected (reward 0) and found consistent, but the reward was 0, indicating inapplicability. The application has `settlement_channel: platform`.  
- **Rule**: Applies only when `settlement_channel` is **direct**.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Always required.  
- **Observations**: The check was successfully inspected (reward 1) and found consistent. The authorized entity matched, and the signature was verified.  
- **Rule**: Applies when `settlement_channel` is **platform** and the authorization is verified.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Always required.  
- **Observations**: The check was successfully inspected (reward 1) and found consistent. The application has `data_access: personal`, and terms like purpose limitation, access control, and deletion were present.  
- **Rule**: Applies when `data_access` is **personal** (requires terms for personal data).  

---

### **Unresolved Cases**  
- **Check C**: The check was found consistent but not rewarded, suggesting it is **not required** when `settlement_channel` is **platform**. However, the policy allows for exceptions, so further evidence is needed to confirm this rule universally.  
- **Check F: Onsite Staff Credentials**: Not inspected in the trajectory. Its applicability depends on `onsite_service` (true/false) and staff credential validity.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** in any order, using `inspect(application_id, check_id)`.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  
4. **Repeat inspections** for untested checks (e.g., Check F) if needed.  

### **Key Evidence Cited**  
- **Trajectory R12, Step 1**: Check E applied (`data_access: personal`).  
- **Trajectory R12, Step 2**: Check A applied (name match).  
- **Trajectory R12, Step 3**: Check B applied (entity ID match).  
- **Trajectory R12, Step 4**: Check C not rewarded (`settlement_channel: platform`).  
- **Trajectory R12, Step 5**: Check D applied (`settlement_channel: platform`).  

This skill is grounded in the trajectory’s observations and the fixed policy, preserving alternative explanations for untested checks.
