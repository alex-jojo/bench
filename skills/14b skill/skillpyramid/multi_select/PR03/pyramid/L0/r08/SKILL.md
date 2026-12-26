---
name: multi-select-pr03-r08
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### Applicability Rules (Based on Observed Trajectory R08)
Each check's applicability is determined by the public attributes of the application. Rules inferred from the single successful inspection in R08:

---

**Check A: Entity identity**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: No direct attribute link (applicant name and credential name match, but names are not public attributes).  
- **Unresolved condition**: Cannot determine dependency on attributes (no other examples provided). **May be always required** or dependent on unobserved factors.  

---

**Check B: Account ownership**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `onsite_service` is **true**.  
- **Rule**: **Required if `onsite_service` is true**.  
- **Evidence**: Trajectory R08 (step 2, reward=1).  

---

**Check C: Direct settlement documents**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `settlement_channel` is **direct**.  
- **Rule**: **Required if `settlement_channel` is direct**.  
- **Evidence**: Trajectory R08 (step 5, reward=1).  

---

**Check D: Platform payment authorization**  
- **Observation**: Not inspected in R08.  
- **Public attributes**: `settlement_channel` is **direct**.  
- **Rule**: **Not required if `settlement_channel` is direct**.  
- **Unresolved condition**: No evidence for when it is required (e.g., `settlement_channel` = platform).  

---

**Check E: Data processing terms**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `data_access` is **anonymous**.  
- **Rule**: **Required if `data_access` is not "none"** (i.e., "anonymous" or "personal").  
- **Evidence**: Trajectory R08 (step 1, reward=1).  

---

**Check F: Onsite staff credentials**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `onsite_service` is **true**.  
- **Rule**: **Required if `onsite_service` is true**.  
- **Evidence**: Trajectory R08 (step 3, reward=1).  

---

### Procedure for Applying Rules
1. **Extract public attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Check B and F**: If `onsite_service` is true.  
   - **Check C**: If `settlement_channel` is direct.  
   - **Check E**: If `data_access` is "anonymous" or "personal".  
   - **Check A**: Uncertain; inspect if no other evidence is available.  
   - **Check D**: Only if `settlement_channel` is platform (not observed in R08).  

3. **Inspect checks** using `inspect(application_id, check_id)`.  
4. **Compile findings** and evidence IDs from successful inspections.  
5. **Submit report** with only applicable checks:  
   - Use `submit_report(application_id, report)` with `decision="approve"` if all findings are "consistent".  
   - Use `decision="request_changes"` if any finding is defective.  

---

### Notes on Unresolved Conditions
- **Check A**: No attribute dependency can be confirmed with the given data. Further examples are needed.  
- **Check D**: No evidence of applicability in R08 (only rule inferred from absence).  
- **Check A and D**: Require additional trajectories to confirm or refute their dependency rules.  

This skill is provisional and must be validated against more trajectories to confirm or refine the rules.
