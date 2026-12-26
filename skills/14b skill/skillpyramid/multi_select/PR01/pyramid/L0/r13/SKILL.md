---
name: multi-select-pr01-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory**
1. **Check F (Onsite Staff Credentials):**  
   - **Applies only when `onsite_service` is `true`.**  
   - In trajectory **R13**, `onsite_service` was `false`, so the first inspection of Check F earned **reward 0** (inapplicable). This aligns with the rule that Check F is not required for offsite services.

2. **Check B (Account Ownership):**  
   - **Applies when `data_access` is not `none` (i.e., `anonymous` or `personal`) AND `supplier_tier` is `premium`.**  
   - In trajectory **R13**, `data_access` was `anonymous` and `supplier_tier` was `premium`, so the first inspection of Check B earned **reward 1** (applicable). This matches the observed condition.

3. **Check A (Entity Identity):**  
   - **Observed as applicable (reward 1) in trajectory R13**, but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly link to this check.  
   - **Unresolved condition:** The rule for Check A is not yet determined. It may depend on attributes not explicitly listed or other factors.

4. **Other Checks (C, D, E):**  
   - **No evidence** in trajectory R13 to determine their applicability rules. Further data is needed.

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service` is `true`.  
2. **Inspect Check B** if `data_access` is `anonymous` or `personal` AND `supplier_tier` is `premium`.  
3. **Inspect Check A** if further evidence links it to attributes (currently unresolved).  
4. **Complete all other checks** (C, D, E) based on future observations.  

---

#### **Report Submission**
- Include only checks that earned **reward 1** (applicable) in the report.  
- Use the observed `evidence_id` and `finding` from valid inspections.  
- If any applicable check has a **defective finding**, submit `request_changes`.  

---

#### **Unresolved Cases**
- **Check A:** No clear attribute dependency from the given data.  
- **Checks C, D, E:** No observations in trajectory R13 to infer rules.  

**Cite:** Trajectory **R13** (step 1–3, reward 0/1 for checks F/B/A).
