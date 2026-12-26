---
name: multi-select-pr11-r19
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Each check's applicability depends on the public attributes of the application. Observations from trajectory **R19** (application `P1`) establish the following rules:

1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
   - **Observation**: In R19, `data_access` was personal and `supplier_tier` was premium. The first inspection of A earned **reward 1**, indicating applicability.  
   - **Unresolved**: No other examples confirm this combination is sufficient or necessary.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
   - **Observation**: In R19, the same attributes as Check A applied. The first inspection of B earned **reward 1**, confirming applicability.  
   - **Unresolved**: No other examples confirm this combination.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: In R19, `settlement_channel` was direct. The first inspection of C earned **reward 1**, confirming applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., platform).

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R19, `settlement_channel` was direct. The first inspection of D earned **reward 0**, indicating inapplicability.  
   - **Unresolved**: No evidence for other conditions.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: In R19, `data_access` was personal. The first inspection of E earned **reward 1**, confirming applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., anonymous data).

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R19, `onsite_service` was false. The first inspection of F earned **reward 0**, indicating inapplicability.  
   - **Unresolved**: No evidence for other conditions.

---

#### **Procedure for Applying the Rules**
1. **Identify the application's public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Map checks to attributes** based on the above rules.  
3. **Inspect only applicable checks** using `inspect(application_id, check_id)`.  
4. **Submit a report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - A decision of **approve** if all findings are consistent; **request_changes** if any finding is defective.  

---

#### **Example Application (R19)**  
- **Attributes**:  
  - `settlement_channel`: direct → **Check C** applies.  
  - `data_access`: personal → **Checks E** applies.  
  - `supplier_tier`: premium and `data_access`: personal → **Checks A and B** apply.  
  - `onsite_service`: false → **Check F** does not apply.  
  - `settlement_channel`: direct → **Check D** does not apply.  

- **Report**:  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V6"},
      {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"},
      {"check_id": "C", "finding": "consistent", "evidence_id": "V5"},
      {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
    ],
    "decision": "request_changes"
  }
  ```  

- **Outcome**: `task_success` was **false** (due to `account_owner_mismatch` in B), but the report was correctly submitted with all applicable checks.

---

#### **Unresolved Cases**
- **Check A and B**: The combination of `data_access` (personal) and `supplier_tier` (premium) is sufficient for applicability, but no evidence confirms it is necessary.  
- **Check D**: No examples confirm applicability when `settlement_channel` is platform.  
- **Check F**: No examples confirm applicability when `onsite_service` is true.  

> **Note**: This skill is provisional and must be validated against additional trajectories to confirm or refine these rules.
