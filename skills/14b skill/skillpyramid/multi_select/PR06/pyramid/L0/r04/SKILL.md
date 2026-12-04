---
name: multi-select-pr06-r04
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the provided trajectory **R04** and its observations, the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applies when:** `settlement_region == "overseas"`  
   - **Observation:** In R04, `settlement_region` was **overseas**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `settlement_region` is **domestic**.

2. **Check B (Account ownership)**  
   - **Applies when:** `data_access == "personal"` **and** `onsite_service == true`  
   - **Observation:** In R04, `data_access` was **personal** and `onsite_service` was **true**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `data_access` is **anonymous** or **none**, or if `onsite_service` is **false**.

3. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R04, `settlement_channel` was **direct**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `settlement_channel` is **platform**.

4. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** In R04, `settlement_channel` was **direct**, and the check was **rewarded 0** (does not apply).  
   - **Unresolved:** No data on whether this applies if `settlement_channel` is **platform**.

5. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"`  
   - **Observation:** In R04, `data_access` was **personal**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `data_access` is **anonymous** or **none**.

6. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true` **and** `supplier_tier == "premium"`  
   - **Observation:** In R04, `onsite_service` was **true** but `supplier_tier` was **standard**, and the check was **rewarded 0** (does not apply).  
   - **Unresolved:** No data on whether this applies if `supplier_tier` is **premium**.

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply the rules** above to determine which checks are required.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - If **any check has a defective finding** (e.g., `finding == "defective"`), set `decision == "request_changes"`.  
   - Otherwise, set `decision == "approve"`.

---

#### **Example for R04**
- **Applicable checks:** A, B, C, E (based on public attributes).  
- **Report:**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
      {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
      {"check_id": "C", "finding": "consistent", "evidence_id": "V4"},
      {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
    ],
    "decision": "approve"
  }
  ```

---

#### **Unresolved Cases**
- **Check D** and **Check F** require additional data to confirm their conditions.  
- **Check B** and **Check E** may depend on combinations of attributes not tested here.  
- **Check A** and **Check C** are confirmed for their respective conditions but need validation for alternate values.
