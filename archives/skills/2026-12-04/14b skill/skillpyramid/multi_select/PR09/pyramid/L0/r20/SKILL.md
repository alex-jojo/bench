---
name: multi-select-pr09-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R20):**

1. **Check A (Entity identity):**  
   - **Applicable when:** Always required (no attributes observed to condition this check).  
   - **Observation:** Applied in this case with `supplier_name` matching the credential.  
   - **Unresolved:** No attributes explicitly tied to this check; requires further validation.

2. **Check B (Account ownership):**  
   - **Applicable when:** `supplier_tier` is **premium**.  
   - **Observation:** Applied here (`supplier_tier: premium`) and found a mismatch.  
   - **Unresolved:** No evidence for other tiers (e.g., standard).  

3. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Observation:** Applied here (`settlement_channel: direct`) with valid documents.  

4. **Check D (Platform payment authorization):**  
   - **Untested possibility:** Not inspected in this case.  
   - **Unresolved:** No attributes or conditions observed to determine applicability.  

5. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Observation:** Applied here (`data_access: personal`) with all terms present.  

6. **Check F (Onsite staff credentials):**  
   - **Not applicable when:** `onsite_service` is **false**.  
   - **Observation:** Not inspected here (`onsite_service: false`).  
   - **Unresolved:** No evidence for `onsite_service: true`.

---

### Procedure for Applying Rules and Submitting the Report

1. **Inspect checks based on attributes:**  
   - Use the observed attributes (`settlement_channel`, `data_access`, `supplier_tier`, `onsite_service`) to determine which checks are required.  
   - Example: If `settlement_channel: direct`, inspect **Check C**. If `data_access: personal`, inspect **Check E**.  

2. **Handle findings:**  
   - Include all applicable checks in the report with their `finding` and `evidence_id`.  
   - If any finding is **defective** (e.g., `account_owner_mismatch`), set the decision to **request_changes**.  

3. **Submit the report:**  
   - Use `submit_report(application_id, report)` after inspecting all applicable checks.  

---

### Key Notes

- **Unresolved Conditions:**  
  - **Check A** and **Check D** require additional data to confirm rules.  
  - **Check F** applicability for `onsite_service: true` is unknown.  

- **Evidence from R20 (Trajectory ID: R20):**  
  - **Check B** was required due to `supplier_tier: premium`.  
  - **Check C** and **Check E** were required due to `settlement_channel: direct` and `data_access: personal`, respectively.  

- **Do not assume** always/never rules from single examples. Validate with additional data.  

--- 

**Example Report for Application P1:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "request_changes"
}
```
