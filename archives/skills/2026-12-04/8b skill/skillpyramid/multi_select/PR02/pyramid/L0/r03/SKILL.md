---
name: multi-select-pr02-r03
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier` is **standard**.  
   - **Evidence**: Trajectory R03 (step 2, reward 1).  
   - **Unresolved**: No counterexamples in this dataset.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Evidence**: Trajectory R03 (step 5, reward 1).  
   - **Unresolved**: No counterexamples in this dataset.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `data_access` is **not none** (i.e., anonymous or personal).  
   - **Evidence**: Trajectory R03 (step 3, reward 0).  
   - **Ruled Out**: When `data_access` is **none**, this check is inapplicable.  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R03 (step 4, reward 0).  
   - **Ruled Out**: When `settlement_channel` is **direct**, this check is inapplicable.  

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **not none** (i.e., anonymous or personal).  
   - **Evidence**: Trajectory R03 (step 6, reward 0).  
   - **Ruled Out**: When `data_access` is **none**, this check is inapplicable.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: Trajectory R03 (step 1, reward 0).  
   - **Ruled Out**: When `onsite_service` is **false**, this check is inapplicable.  

---

#### **Procedure for Applying Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**:  
   - Use the above rules to determine which checks are required.  
   - For example:  
     - If `data_access` is **none**, skip Checks C and E.  
     - If `settlement_channel` is **direct**, skip Check D.  
3. **Inspect Applicable Checks**:  
   - Perform `inspect(application_id, check_id)` for each applicable check.  
   - Collect findings and evidence IDs from successful inspections.  
4. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report` with `decision: approve` if all findings are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**
- **Check A and B**: No evidence of alternative conditions (e.g., `supplier_tier: premium`).  
- **Check C/E**: No data for `data_access: anonymous` or `personal`.  
- **Check D**: No data for `settlement_channel: platform`.  

---

#### **Example for New Application**
If a new application has:  
- `settlement_region: domestic`  
- `settlement_channel: direct`  
- `data_access: none`  
- `onsite_service: false`  
- `supplier_tier: standard`  

**Applicable Checks**: A, B.  
**Report**: Include findings for A and B; submit with `decision: approve` if consistent.  

**Note**: Always verify against the full policy and historical records for edge cases.
