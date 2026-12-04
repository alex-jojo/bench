---
name: multi-select-pr08-r12
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**  
Based on the trajectory **R12** (application **P1**), the following checks were **applicable** and rewarded with `1` during their first successful inspection:  

1. **Check E (Data processing terms):**  
   - **Applicable when** `data_access` is **not** `none`.  
   - In this case, `data_access` was `anonymous`, and the check passed (`finding: consistent`).  
   - **Unresolved:** Does this rule apply if `data_access` is `personal`? No evidence here.  

2. **Check A (Entity identity):**  
   - **Applicable** regardless of public attributes (no attributes explicitly tied to this check).  
   - The check passed (`finding: consistent`) when the applicant’s name matched the credential.  
   - **Unresolved:** Is this check always required? No evidence of exceptions.  

3. **Check C (Direct settlement documents):**  
   - **Applicable when** `settlement_channel` is `direct`.  
   - In this case, `settlement_channel` was `direct`, and the check passed (`finding: consistent`).  
   - **Unresolved:** Does this apply if `settlement_channel` is `platform`? No evidence here.  

---

#### **Untested Checks**  
The following checks were **not inspected** in this trajectory and remain untested:  
- **B (Account ownership):** No evidence of applicability conditions.  
- **D (Platform payment authorization):** No evidence of applicability conditions.  
- **F (Onsite staff credentials):** No evidence of applicability conditions.  

---

#### **Policy Constraints**  
- Each check depends on **at most two attributes** (e.g., `settlement_channel` and `data_access`).  
- **No check** is tied to `supplier_name` or `material_handles` (e.g., `M1`, `M5`).  
- **Single example** cannot confirm "always" or "never" rules.  

---

#### **Procedure for Future Applications**  
1. **Inspect checks** based on observed conditions:  
   - **Check E** if `data_access` is `anonymous` or `personal`.  
   - **Check A** always.  
   - **Check C** if `settlement_channel` is `direct`.  
2. **Ignore untested checks** (B, D, F) unless new evidence emerges.  
3. **Submit report** with findings and evidence IDs for applicable checks.  
4. **Decision:**  
   - `approve` if all applicable checks are `consistent`.  
   - `request_changes` if any applicable check is `defective`.  

---

#### **Caveats**  
- **No evidence** for checks B, D, F.  
- **Ambiguity** in Check A’s dependency (always required?).  
- **Single trajectory** limits generalization; more data needed for certainty.  

---  
**Trajectory Reference:** R12 (steps 1–4).
