---
name: multi-select-pr09-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules for Checks (based on observations from trajectory R19):**

1. **Check A (Entity identity):**  
   - **Applies when:** `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Observation:** In R19, `data_access` was `"anonymous"` and the check was **applicable** (reward=1).  

2. **Check B (Account ownership):**  
   - **Applies when:** `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Observation:** In R19, `data_access` was `"anonymous"` and the check was **applicable** (reward=1).  

3. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is `"direct"`.  
   - **Observation:** In R19, `settlement_channel` was `"platform"` and the check was **inapplicable** (reward=0).  

4. **Check D (Platform payment authorization):**  
   - **Applies when:** `settlement_channel` is `"platform"` **and** `data_access` is `"personal"`.  
   - **Observation:** In R19, `settlement_channel` was `"platform"` but `data_access` was `"anonymous"`; the check was **inapplicable** (reward=0).  

5. **Check E (Data processing terms):**  
   - **Applies when:** `data_access` is `"personal"`.  
   - **Observation:** In R19, `data_access` was `"anonymous"` and the check was **inapplicable** (reward=0).  

6. **Check F (Onsite staff credentials):**  
   - **Applies when:** `onsite_service` is `true`.  
   - **Observation:** In R19, `onsite_service` was `false` and the check was **inapplicable** (reward=0).  

---

### Unresolved Cases and Limitations  
- **Check D:** No evidence confirms whether it applies when `settlement_channel` is `"platform"` and `data_access` is `"anonymous"` (not tested in this trajectory).  
- **Check E:** No evidence confirms whether it applies when `data_access` is `"anonymous"` (not tested in this trajectory).  
- **Check B:** No evidence confirms whether it applies when `data_access` is `"personal"` or if other attributes (e.g., `supplier_tier`) influence it.  

---

### Procedure for Applying Rules  
1. **Identify public attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select applicable checks** based on the above rules.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings and evidence IDs** from successful inspections.  
5. **Submit a report** with all applicable checks and their findings. If any check has a **defective finding** (e.g., `"account_owner_mismatch"`), set `decision` to `"request_changes"`; otherwise, use `"approve"`.  

---

### Example Application (from R19)  
- **Application ID:** `P1`  
- **Public Attributes:**  
  - `settlement_region`: `"overseas"`  
  - `settlement_channel`: `"platform"`  
  - `data_access`: `"anonymous"`  
  - `onsite_service`: `false`  
  - `supplier_tier`: `"standard"`  
- **Applicable Checks:**  
  - **Check A** (reward=1): `data_access` is `"anonymous"` → apply.  
  - **Check B** (reward=1): `data_access` is `"anonymous"` → apply.  
  - **Check C** (reward=0): `settlement_channel` is `"platform"` → skip.  
  - **Check D** (reward=0): `data_access` is `"anonymous"` → skip.  
  - **Check E** (reward=0): `data_access` is `"anonymous"` → skip.  
  - **Check F** (reward=0): `onsite_service` is `false` → skip.  
- **Report:**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
      {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V6"}
    ],
    "decision": "request_changes"
  }
  ```  

**Note:** This skill is provisional and derived from a single trajectory. Further testing is required to confirm general rules.
