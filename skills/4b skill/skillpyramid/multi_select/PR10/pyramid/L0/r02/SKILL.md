---
name: multi-select-pr10-r02
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: Trajectory `R02`, step 5. Reward `1` for successful inspection.  
   - **Reason**: The check was applied and validated (finding: *consistent*) when `data_access` is **personal**.

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory `R02`, step 3. Reward `1` for successful inspection.  
   - **Reason**: The check was applied and validated (finding: *consistent*) when `supplier_tier` is **premium**.

3. **Check C (Direct Settlement Documents)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R02`, step 2. Reward `0` for first successful inspection.  
   - **Reason**: The check was not applied (reward `0`) when `settlement_channel` is **direct**. It may apply when `settlement_channel` is **platform** (untested in this case).

4. **Check D (Platform Payment Authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R02`, step 4. Reward `0` for first successful inspection.  
   - **Reason**: The check was not applied (reward `0`) when `settlement_channel` is **direct**. It may apply when `settlement_channel` is **platform** (untested in this case).

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: Trajectory `R02`, step 1. Reward `1` for successful inspection.  
   - **Reason**: The check was applied and validated (finding: *consistent*) when `data_access` is **personal**.

6. **Check F (Onsite Staff Credentials)**  
   - **Does not apply when**: `onsite_service` is **false**.  
   - **Evidence**: Trajectory `R02`, step 6. Reward `0` for first successful inspection.  
   - **Reason**: The check was not applied (reward `0`) when `onsite_service` is **false**. It may apply when `onsite_service` is **true** (untested in this case).

---

### **Key Distinctions**
- **Tested Possibility**:  
  - **Check E** applies when `data_access` is **personal** (confirmed in `R02`).  
  - **Check B** applies when `supplier_tier` is **premium** (confirmed in `R02`).  

- **Untested Possibility**:  
  - **Check C** and **D** may apply when `settlement_channel` is **platform** (unconfirmed in this case).  
  - **Check F** may apply when `onsite_service` is **true** (unconfirmed in this case).  

---

### **Procedure for Applying Rules**
1. **For Check A**:  
   - If `data_access` is **personal**, inspect and validate.  
   - Else, skip.  

2. **For Check B**:  
   - If `supplier_tier` is **premium**, inspect and validate.  
   - Else, skip.  

3. **For Check C**:  
   - If `settlement_channel` is **platform**, inspect and validate.  
   - Else, skip (confirmed in `R02`).  

4. **For Check D**:  
   - If `settlement_channel` is **platform**, inspect and validate.  
   - Else, skip (confirmed in `R02`).  

5. **For Check E**:  
   - If `data_access` is **personal**, inspect and validate.  
   - Else, skip.  

6. **For Check F**:  
   - If `onsite_service` is **true**, inspect and validate.  
   - Else, skip (confirmed in `R02`).  

---

### **Final Report Submission**
- **Include only applicable checks** (A, B, E in `R02`).  
- **Decision**: `approve` if all applicable checks are consistent.  
- **Evidence IDs**: Use `V5` (A), `V3` (B), `V1` (E).  
- **Remaining Calls**: Complete all applicable checks even if defects are found.  

**Note**: Unconfirmed rules (e.g., Check C/D/F for `platform`/`true`) require further validation in other trajectories.
