---
name: multi-select-pr12-r05
description: |
  Provisional Skill: Supplier Application Review Policy Rules
---

### Provisional Skill: Supplier Application Review Policy Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is `anonymous` or `personal`.  
   - **Evidence**: In trajectory R05, `data_access` was `anonymous`, and Check A was inspected (reward 1).  
   - **Unresolved**: No evidence for `data_access = personal` in this case.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: Trajectory R05 used `settlement_channel = platform`, and Check B was inspected (reward 1).  
   - **Unresolved**: No data on other `settlement_channel` values (e.g., `direct`).  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: Trajectory R05 used `settlement_channel = platform`, and Check D would be required by policy.  
   - **Unresolved**: Not inspected in this case; no explicit evidence.  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is `anonymous` or `personal`.  
   - **Evidence**: Trajectory R05 used `data_access = anonymous`, and Check E was inspected (reward 1).  
   - **Unresolved**: No evidence for `data_access = personal` in this case.  

5. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is `direct`.  
   - **Evidence**: Trajectory R05 used `settlement_channel = platform`, so Check C is **not applicable** here.  
   - **Unresolved**: No data on `settlement_channel = direct` in this case.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service = true`.  
   - **Evidence**: Trajectory R05 used `onsite_service = false`, so Check F is **not applicable** here.  
   - **Unresolved**: No data on `onsite_service = true` in this case.  

---

#### **Observations for Recorded Conditions**
- **Check A**: Applied due to `data_access = anonymous`. Finding: `subject_identity_mismatch` (material defect).  
- **Check B**: Applied due to `settlement_channel = platform`. Finding: `consistent`.  
- **Check E**: Applied due to `data_access = anonymous`. Finding: `consistent`.  

**Untested Possibilities**:  
- Check D may depend on `settlement_channel = platform` (untested in this case).  
- Check C may depend on `settlement_channel = direct` (untested in this case).  

**Evidence Rules Out**:  
- Check C and F are not applicable when `settlement_channel = platform` and `onsite_service = false`, respectively.  

---

#### **Procedure for Applying Rules**
1. **Inspect applicable checks** based on the five public attributes:  
   - Use `data_access` to trigger Checks A and E.  
   - Use `settlement_channel` to trigger Checks B and D.  
   - Use `onsite_service` to trigger Check F.  
2. **Submit a report** with all applicable checks, findings, and evidence IDs.  
3. **Decision**:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check A in this case).  
   - Use `approve` if all applicable checks are consistent.  

**Note**: This skill is derived from a single trajectory and assumes fixed policy rules. Additional data is needed to confirm generalizations.
