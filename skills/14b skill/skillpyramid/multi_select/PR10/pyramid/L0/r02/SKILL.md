---
name: multi-select-pr10-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Single Observed Episode)**
1. **Check A (Entity identity):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Evidence:** In trajectory `R02`, `supplier_tier` was `premium`, and `check A` was marked applicable (reward `1`).  

2. **Check B (Account ownership):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Evidence:** In `R02`, `supplier_tier` was `premium`, and `check B` was marked applicable (reward `1`).  

3. **Check C (Direct settlement documents):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** In `R02`, `settlement_channel` was `direct`, and `check C` was marked inapplicable (reward `0`).  

4. **Check D (Platform payment authorization):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** In `R02`, `settlement_channel` was `direct`, and `check D` was marked inapplicable (reward `0`).  

5. **Check E (Data processing terms):**  
   - **Applies** when `data_access` is **personal**.  
   - **Evidence:** In `R02`, `data_access` was `personal`, and `check E` was marked applicable (reward `1`).  

6. **Check F (Onsite staff credentials):**  
   - **Does not apply** when `onsite_service` is **false**.  
   - **Evidence:** In `R02`, `onsite_service` was `false`, and `check F` was marked inapplicable (reward `0`).  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access` is `personal`, include **Check E**.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Use the returned `finding` and `evidence_id` for the report.  

4. **Submit a report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - **Decision:** `approve` if all findings are `consistent`; `request_changes` if any finding is `defective`.  

---

#### **Unresolved Cases**
- **No evidence** for conditions when attributes conflict (e.g., `data_access = personal` and `supplier_tier = standard`).  
- **Single-episode observation** limits generalization; rules may not hold across all applications.  
- **No data** on how `settlement_region` (domestic/overseas) affects check applicability.  

---

#### **Example Report (Based on `R02`)**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill is provisional and must be validated with additional episodes.
