---
name: multi-select-pr08-r10
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Applicability Rules for Checks**
Each check is required based on specific combinations of the five public attributes. Observations from trajectory **R10** (application `P1`) establish the following rules:

1. **Check A (Entity identity)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In `R10`, `onsite_service: true` → Check A was applied (reward 1).  
   - **Unresolved**: Whether this rule holds if `onsite_service: false` (no evidence in this trajectory).

2. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In `R10`, `data_access: anonymous` → Check B was applied (reward 1).  
   - **Unresolved**: No evidence of cases where `data_access: none` (could be inapplicable).

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **"direct"**.  
   - **Observation**: In `R10`, `settlement_channel: platform` → Check C was **not** applied (reward 0).  
   - **Evidence rules out**: `settlement_channel: platform` → Check C is inapplicable.  
   - **Untested**: Whether `settlement_channel: direct` would trigger Check C (no evidence in this trajectory).

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **"platform"**.  
   - **Observation**: In `R10`, `settlement_channel: platform` → Check D was applied (reward 1).  
   - **Unresolved**: No evidence of cases where `settlement_channel: direct` (could be inapplicable).

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In `R10`, `data_access: anonymous` → Check E was applied (reward 1).  
   - **Unresolved**: No evidence of cases where `data_access: none` (could be inapplicable).

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In `R10`, `onsite_service: true` → Check F was applied (reward 1).  
   - **Unresolved**: Whether this rule holds if `onsite_service: false` (no evidence in this trajectory).

---

#### **Procedure for Applying Rules**
1. **Determine attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above:  
   - If `onsite_service: true` → Include **A** and **F**.  
   - If `data_access: anonymous` or `personal` → Include **B** and **E**.  
   - If `settlement_channel: platform` → Include **D**.  
   - If `settlement_channel: direct` → Include **C** (not in this trajectory).  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Record `finding` and `evidence_id` from the tool response.  

4. **Submit report** with:  
   - Only checks that were **applied** (based on rules).  
   - `decision: approve` if all findings are "consistent"; `request_changes` if any finding is "defective".  

---

#### **Critical Observations from R10**
- **Check C was incorrectly included** in the report despite `settlement_channel: platform` (reward 0). This likely caused `task_success: false`, as inapplicable checks must be excluded.  
- **All other checks** (A, B, D, E, F) were correctly applied and included in the report.  

---

#### **Unresolved Cases**
- **Check C**: No evidence of cases where `settlement_channel: direct` (could be required).  
- **Check A and F**: No evidence of cases where `onsite_service: false` (could be inapplicable).  
- **Check B and E**: No evidence of cases where `data_access: none` (could be inapplicable).  

This skill is provisional and must be validated with additional trajectories.
