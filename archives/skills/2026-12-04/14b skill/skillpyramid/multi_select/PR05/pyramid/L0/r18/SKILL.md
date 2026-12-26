---
name: multi-select-pr05-r18
description: |
  Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)
---

### Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)

#### Applicability Rules (Based on Trajectory R18)
Each check's applicability depends on **at most two** of the five public attributes. The following rules are inferred from the first successful inspection of each check in trajectory R18 (application P1):

---

**Check A: Entity identity**  
- **Applies when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation**: In R18, `data_access` was `anonymous` (reward 1).  
- **Evidence**: `data_access` ≠ `none` → Check A is required.  

---

**Check B: Account ownership**  
- **Applies when**: `supplier_tier` is `standard`.  
- **Observation**: In R18, `supplier_tier` was `standard` (reward 1).  
- **Evidence**: `supplier_tier` = `standard` → Check B is required.  

---

**Check C: Direct settlement documents**  
- **Applies when**: `settlement_channel` is `direct`.  
- **Observation**: In R18, `settlement_channel` was `platform` (reward 0).  
- **Evidence**: `settlement_channel` ≠ `direct` → Check C is not required.  

---

**Check D: Platform payment authorization**  
- **Applies when**: `settlement_channel` is `platform`.  
- **Observation**: In R18, `settlement_channel` was `platform` (reward 1).  
- **Evidence**: `settlement_channel` = `platform` → Check D is required.  

---

**Check E: Data processing terms**  
- **Applies when**: `data_access` is `personal`.  
- **Observation**: In R18, `data_access` was `anonymous` (reward 0).  
- **Evidence**: `data_access` ≠ `personal` → Check E is not required.  

---

**Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service` is `true`.  
- **Observation**: In R18, `onsite_service` was `false` (reward 0).  
- **Evidence**: `onsite_service` ≠ `true` → Check F is not required.  

---

### Unresolved Cases
- **Check B**: Could depend on a second attribute (e.g., `data_access`). No evidence to confirm or refute this.  
- **Check E**: Only one example (`data_access` = `anonymous`) is available. No data on `data_access` = `personal`.  
- **Check C**: Only one example (`settlement_channel` = `platform`) is available. No data on `settlement_channel` = `direct`.  

---

### Procedure for Future Applications
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply rules** to determine required checks:  
   - **Always required**: Check A if `data_access` is not `none`.  
   - **Conditional**:  
     - Check B if `supplier_tier` = `standard`.  
     - Check C if `settlement_channel` = `direct`.  
     - Check D if `settlement_channel` = `platform`.  
     - Check E if `data_access` = `personal`.  
     - Check F if `onsite_service` = `true`.  
3. **Inspect all required checks** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs for all applicable checks.  
   - Use `submit_report(application_id, report)` with:  
     - `decision`: `approve` if all findings are `consistent`.  
     - `request_changes` if any finding is `defective`.  

---

### Notes
- This skill is **provisional** and based on **one trajectory**.  
- **Unresolved conditions** (e.g., Check B with `data_access` = `personal`) require further data.  
- **Do not assume** a check is always required or never required based on this single example.  
- **Cite trajectory R18** for all claims.
