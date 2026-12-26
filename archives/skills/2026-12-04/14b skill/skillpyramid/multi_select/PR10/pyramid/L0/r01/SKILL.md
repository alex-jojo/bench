---
name: multi-select-pr10-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R01**
1. **Check A (Entity identity):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Observation:** In R01, `supplier_tier: premium` and the first inspection of A returned `reward: 1` (applies).  
   - **Unresolved:** No evidence for `supplier_tier: standard` or other attributes (e.g., `data_access`, `settlement_region`).

2. **Check B (Account ownership):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Observation:** In R01, `supplier_tier: premium` and the first inspection of B returned `reward: 1` (applies).  
   - **Unresolved:** No evidence for `supplier_tier: standard` or other attributes.

3. **Check E (Data processing terms):**  
   - **Does not apply** when `data_access` is **anonymous**.  
   - **Observation:** In R01, `data_access: anonymous` and the first inspection of E returned `reward: 0` (inapplicable).  
   - **Unresolved:** No evidence for `data_access: personal` or `none`.

4. **Checks C, D, F:**  
   - **Unresolved conditions.**  
   - **No inspections** were performed for these checks in R01.  
   - **Possible dependencies:**  
     - **C (Direct settlement documents):** May depend on `settlement_channel: direct` (observed in R01).  
     - **D (Platform payment authorization):** May depend on `settlement_channel: platform`.  
     - **F (Onsite staff credentials):** May depend on `onsite_service: true` (observed as `false` in R01).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks A and B** if `supplier_tier: premium`.  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")`.  
   - Include findings in the report if applicable.  

2. **Inspect check E** only if `data_access: personal`.  
   - Skip if `data_access: anonymous` or `none`.  

3. **For checks C, D, F:**  
   - **Do not inspect** unless evidence links them to specific attributes (e.g., `settlement_channel: direct` for C, `onsite_service: true` for F).  
   - **Unresolved:** No rules confirmed for these checks in the given data.  

---

#### **Report Submission**
- **Decision:**  
  - **Approve** if all applicable checks pass (e.g., A and B in R01).  
  - **Request changes** if any applicable check fails (e.g., E in R01 failed due to missing terms).  

- **Example Report (from R01):**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
      {"check_id": "B", "finding": "consistent", "evidence_id": "V1"}
    ],
    "decision": "approve"
  }
  ```

---

#### **Unresolved Cases**
- **Checks C, D, F:** No evidence links them to attributes in R01.  
- **Check E:** Only tested for `data_access: anonymous` (inapplicable). Need data for `data_access: personal` to confirm applicability.  
- **Supplier_tier: standard:** No checks were tested for this tier.  

---

**Citations:**  
- Trajectory R01, steps 1–3 (inspections of A, B, E).  
- Reward logic: First valid inspection reward = 1 (applies) or 0 (inapplicable).
