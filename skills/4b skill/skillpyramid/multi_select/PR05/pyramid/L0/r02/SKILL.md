---
name: multi-select-pr05-r02
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward 1) regardless of attributes.  
- **Rule**: Always applies.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward 1) regardless of attributes.  
- **Rule**: Always applies.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when `settlement_channel` is **direct**.  
- **Evidence**: Inspected (reward 1) because `settlement_channel` is "direct".  
- **Rule**: Applies if `settlement_channel` is direct.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel` is **platform**.  
- **Evidence**: Inspected (reward 0) because `settlement_channel` is "direct", ruling out applicability in this case.  
- **Rule**: Applies if `settlement_channel` is platform.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal**.  
- **Evidence**: Inspected (reward 1) because `data_access` is "personal".  
- **Rule**: Applies if `data_access` is personal.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Evidence**: Inspected (reward 0) because `onsite_service` is "false", ruling out applicability in this case.  
- **Rule**: Applies if `onsite_service` is true.  

---

### Unresolved Cases  
- **Check B**: While the check was applied in this case, the policy could depend on `supplier_tier` (premium) or other attributes. No evidence in this trajectory confirms or rules out this dependency.  
- **Check D/F**: The negative rewards (0) for these checks in this case do not confirm a universal rule, as the policy may vary based on other attributes not observed here.  

### Final Report Procedure  
1. **Inspect all checks** based on the five attributes:  
   - **A, B**: Always required.  
   - **C**: If `settlement_channel` is direct.  
   - **E**: If `data_access` is personal.  
   - **D/F**: If `settlement_channel` is platform or `onsite_service` is true, respectively.  
2. **Submit findings**: Include only applicable checks with their evidence IDs.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

### Cited Trajectory  
- **Trajectory R02**:  
  - Check **E** (reward 1): `data_access` is personal → applies.  
  - Check **C** (reward 1): `settlement_channel` is direct → applies.  
  - Check **B** (reward 1): Always applies.  
  - Check **A** (reward 1): Always applies.  
  - Check **D** (reward 0): `settlement_channel` is direct → does not apply.  
  - Check **F** (reward 0): `onsite_service` is false → does not apply.  

This skill is grounded in the observed conditions and rules derived from the trajectory. Unresolved dependencies (e.g., Check B) require further evidence.
