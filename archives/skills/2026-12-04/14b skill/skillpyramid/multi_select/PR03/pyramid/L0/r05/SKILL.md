---
name: multi-select-pr03-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R05)**  
Each check is required under the following conditions. These rules are derived from the first successful inspection in the provided trajectory and are provisional due to limited data.

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied in R05 with `supplier_tier: premium`. No attributes explicitly tied to this check.  

2. **Check B (Account ownership)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: Applied in R05 with `data_access: personal`.  

3. **Check C (Direct settlement documents)**  
   - **Required when `settlement_channel` is "direct"**.  
   - *Observation*: Not applied in R05 (`settlement_channel: platform`).  

4. **Check D (Platform payment authorization)**  
   - **Required when `settlement_channel` is "platform"**.  
   - *Observation*: Applied in R05 with `settlement_channel: platform`.  

5. **Check E (Data processing terms)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: Applied in R05 with `data_access: personal`.  

6. **Check F (Onsite staff credentials)**  
   - **Required when `onsite_service` is true**.  
   - *Observation*: Applied in R05 with `onsite_service: true`.  

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the above rules.  
   - Example: For `data_access: personal`, apply checks **B** and **E**.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Use the returned `evidence_id` and `finding` in the report.  

4. **Submit the report** with all applicable checks:  
   - If any finding is **defective** (e.g., `account_owner_mismatch`), set `decision: request_changes`.  
   - Otherwise, set `decision: approve`.  

---

#### **Unresolved Cases**  
- **Check A**: No attributes explicitly tied to its applicability. Requires further data to confirm if it is always required.  
- **Check B**: Only tested with `data_access: personal`. Unknown if it applies to other `data_access` values.  
- **Check C**: Not tested in this trajectory. Assume rule holds unless contradicted by future data.  

---

#### **Example Report (Based on R05)**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  

**Note**: This report includes only checks applicable to the attributes in R05. Check C was omitted because `settlement_channel: platform` does not trigger it.
