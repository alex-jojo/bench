---
name: multi-select-pr07-r07
description: |
  Skill: Supplier Review Applicability Rules
---

### Skill: Supplier Review Applicability Rules

**Checks and Applicability Rules:**

1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is `none`.  
   - **Observation**: In the trajectory, `data_access` was `none`, and Check A was applied with a consistent finding.  
   - **Unresolved**: No evidence directly links `data_access` to entity identity checks.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is `standard` and `data_access` is `none`.  
   - **Observation**: In the trajectory, `supplier_tier` was `standard` and `data_access` was `none`, and Check B was applied with an account owner mismatch.  
   - **Unresolved**: No direct public attribute links to account owner entity IDs.  

3. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: In the trajectory, `settlement_channel` was `platform`, and Check D was applied with a consistent finding.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: In the trajectory, `onsite_service` was `true`, and Check F was applied with a consistent finding.  

**Untested Possibility**:  
Check B might also apply when `settlement_region` is `overseas`, but this is not confirmed by the trajectory.  

**Evidence Rules Out**:  
- Check A does not apply when `data_access` is `personal` (no evidence in the trajectory).  
- Check B does not apply when `supplier_tier` is `premium` (no evidence in the trajectory).  

**Final Report Procedure**:  
1. **Inspect** all checks based on the above rules.  
2. **Submit** a report with findings and evidence IDs for all applicable checks.  
3. **Decision**: Use `request_changes` if any check fails (e.g., Check B in the trajectory), otherwise `approve`.  

**Cited Trajectory**:  
- **Trajectory ID**: R07  
- **Steps**:  
  - Check D (step 1) applied due to `settlement_channel` = `platform`.  
  - Check F (step 2) applied due to `onsite_service` = `true`.  
  - Check B (step 3) applied due to `supplier_tier` = `standard` and `data_access` = `none`.  
  - Check A (step 4) applied due to `data_access` = `none`.  

**Unresolved Conditions**:  
- The applicability of Check B and Check A when `data_access` is `personal` or `supplier_tier` is `premium` remains untested.  
- The link between `settlement_region` and Check B is not established.  

**Skill Output**:  
```markdown
### Supplier Review Applicability Rules

**Check A (Entity Identity)**  
- **Applies when**: `data_access` is `none`.  
- **Observation**: Applied in R07 with `data_access` = `none`.  

**Check B (Account Ownership)**  
- **Applies when**: `supplier_tier` = `standard` and `data_access` = `none`.  
- **Observation**: Applied in R07 with `supplier_tier` = `standard` and `data_access` = `none`.  

**Check D (Platform Payment Authorization)**  
- **Applies when**: `settlement_channel` = `platform`.  
- **Observation**: Applied in R07 with `settlement_channel` = `platform`.  

**Check F (Onsite Staff Credentials)**  
- **Applies when**: `onsite_service` = `true`.  
- **Observation**: Applied in R07 with `onsite_service` = `true`.  

**Untested Possibility**: Check B may apply when `settlement_region` = `overseas`.  
**Evidence Rules Out**: Check A does not apply when `data_access` = `personal`. Check B does not apply when `supplier_tier` = `premium`.  
```
