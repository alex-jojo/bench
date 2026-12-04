---
name: multi-select-pr10-r11
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### Applicability Rules (Confirmed from Trajectory R11)
1. **Check F (Onsite staff credentials)**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observation:** In R11, `onsite_service: true` triggered inspection of Check F, which found "consistent" credentials.  
   - **Evidence:** Trajectory R11, step 1 (F inspection).

2. **Check A (Entity identity)**  
   - **Unresolved:** The example shows Check A was applicable, but no attributes were explicitly tied to its requirement.  
   - **Observation:** Inspected in R11 (step 2), but no attribute conditions were tested.  
   - **Unresolved Case:** Cannot confirm if A depends on attributes (e.g., `supplier_name` matching credentials) or is always required.

3. **Check B (Account ownership)**  
   - **Unresolved:** Inspected in R11 (step 3), but no attribute conditions were tested.  
   - **Observation:** Finding was "account_owner_mismatch," but applicability was not tied to any attributes.  
   - **Unresolved Case:** Cannot confirm if B is always required or depends on attributes (e.g., `applicant_entity_id` vs. `account_owner_entity_id`).

---

#### Untested Checks (No Evidence in R11)
- **Check C (Direct settlement documents):**  
  - **Possibility:** May depend on `settlement_channel` (e.g., required if `direct`).  
  - **Unresolved:** Not inspected in R11 (settlement_channel: direct).  

- **Check D (Platform payment authorization):**  
  - **Possibility:** May depend on `settlement_channel` (e.g., required if `platform`).  
  - **Unresolved:** Not inspected in R11 (settlement_channel: direct).  

- **Check E (Data processing terms):**  
  - **Possibility:** May depend on `data_access` (e.g., required if `personal`).  
  - **Unresolved:** Not inspected in R11 (data_access: anonymous).  

---

#### Procedure for Future Applications
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Checks A and B** unconditionally (based on R11, but unresolved).  
3. **Inspect Checks C, D, E** based on attributes:  
   - **C:** If `settlement_channel: direct`.  
   - **D:** If `settlement_channel: platform`.  
   - **E:** If `data_access: personal`.  
4. **Submit Report** with findings, evidence IDs, and decision (`request_changes` if any finding is defective).  

---

#### Notes
- **R11** confirms Check F’s rule but does not resolve A/B’s conditions.  
- **No evidence** rules out other possibilities for A/B/C/D/E.  
- **Multiple trajectories** would be needed to confirm rules for A, B, C, D, E.
