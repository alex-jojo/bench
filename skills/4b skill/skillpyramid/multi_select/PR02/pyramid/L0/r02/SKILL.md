---
name: multi-select-pr02-r02
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Evidence**: Trajectory `R02`, step 1: Reward `1` for first valid inspection, finding `consistent`.  
   - **Reason**: The check is always applicable, regardless of attributes.  

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Evidence**: Trajectory `R02`, step 3: Reward `1` for first valid inspection, finding `consistent`.  
   - **Reason**: The check is always applicable, regardless of attributes.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory `R02` (not inspected).  
   - **Unresolved**: No observations for this check in the trajectory.  

4. **Check D (Platform Payment Authorization)**  
   - **Required when `settlement_channel` is `platform`**.  
   - **Evidence**: Trajectory `R02` (not inspected).  
   - **Unresolved**: No observations for this check in the trajectory.  

5. **Check E (Data Processing Terms)**  
   - **Required when `data_access` is `personal`**.  
   - **Evidence**: Trajectory `R02` (not inspected).  
   - **Unresolved**: No observations for this check in the trajectory.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required when `onsite_service` is `true`**.  
   - **Evidence**: Trajectory `R02`, step 2: Reward `0` for first valid inspection, finding `consistent`.  
   - **Reason**: The check is not applicable when `onsite_service` is `false`, as observed here.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - **Check C, D, E**: No observations in the trajectory to confirm their applicability.  
  - **Check F**: The check was inspected but not applied due to `onsite_service` being `false`.  

- **Ruled-Out**:  
  - **Check F**: Not required when `onsite_service` is `false` (as in this case).  
  - **Check C**: Not required when `settlement_channel` is `platform` (as in this case).  

---

#### **Alternative Explanations**  
- **Check B**: The reward `1` for `check B` suggests it is always required, but no attributes directly influence its applicability.  
- **Check A**: The reward `1` confirms it is always required, regardless of attributes.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five attributes:  
   - **Check A**: Always required.  
   - **Check B**: Always required.  
   - **Check C**: If `settlement_channel` is `direct`, inspect.  
   - **Check D**: If `settlement_channel` is `platform`, inspect.  
   - **Check E**: If `data_access` is `personal`, inspect.  
   - **Check F**: If `onsite_service` is `true`, inspect.  

2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - **Approve** if all applicable checks pass.  
   - **Request changes** if any check has a defective finding.  

---

#### **Citations**  
- **Check F**: Trajectory `R02`, step 2.  
- **Check A and B**: Trajectory `R02`, steps 1 and 3.  
- **Unresolved checks**: No observations in the trajectory.  

This skill is derived from the observed rewards and findings in the provided trajectory, preserving alternative explanations for untested cases.
