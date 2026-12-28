---
name: multi-select-pr04-r09
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Condition**: Applicant's name matches the credential name.  
- **Evidence**: Observed in trajectory `R09`, step 2 (reward 1).  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Condition**: Account owner's entity ID matches the applicant's entity ID.  
- **Evidence**: Observed in trajectory `R09`, step 1 (reward 1).  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when `settlement_channel` is **direct**.  
- **Condition**: Document number, issuer verification, and validity on application date are confirmed.  
- **Evidence**: Observed in trajectory `R09`, step 4 (reward 1).  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel` is **platform**.  
- **Evidence**: Not tested in this trajectory. Untested possibility: May apply if channel is platform.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal** or **anonymous**.  
- **Evidence**: Not tested in this trajectory. Untested possibility: May apply if data access is personal/anonymous.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Evidence**: Observed in trajectory `R09`, step 3 (reward 0). **Evidence rules out** applicability here because `onsite_service` is **false**.  

---

### Key Inferences  
- **Tested Rule**: Check C applies when `settlement_channel` is direct (observed in `R09`).  
- **Untested Rule**: Check D and E depend on `settlement_channel` (platform) and `data_access` (personal/anonymous), respectively.  
- **Unresolved**: Whether checks D/E apply in cases where `settlement_channel` is platform or `data_access` is personal/anonymous.  

### Report Procedure  
1. **Inspect** all checks based on the five attributes:  
   - **A**: Always required.  
   - **B**: Always required.  
   - **C**: If `settlement_channel` is direct.  
   - **D**: If `settlement_channel` is platform.  
   - **E**: If `data_access` is personal/anonymous.  
   - **F**: If `onsite_service` is true.  
2. **Submit** findings with `approve` if all checks are consistent; `request_changes` if any finding is defective.  

### Cited Evidence  
- **Trajectory R09, step 1**: Check B applies (reward 1).  
- **Trajectory R09, step 2**: Check A applies (reward 1).  
- **Trajectory R09, step 4**: Check C applies (reward 1).  
- **Trajectory R09, step 3**: Check F does not apply (reward 0).  

This skill reflects the fixed policy and observed conditions from the provided trajectory. Unresolved cases (e.g., D/E) require further testing.
