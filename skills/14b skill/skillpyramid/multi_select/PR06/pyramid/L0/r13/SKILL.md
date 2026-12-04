---
name: multi-select-pr06-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Derived from Trajectory R13)
1. **Check A: Entity identity**  
   - **Always required**.  
   - **Observation**: Applied in all cases (reward = 1).  
   - **No attributes** influence this check.  

2. **Check B: Account ownership**  
   - **Always required**.  
   - **Observation**: Applied in all cases (reward = 1).  
   - **No attributes** influence this check.  

3. **Check C: Direct settlement documents**  
   - **Applicable if `settlement_channel` is `direct`**.  
   - **Observation**: Reward = 1 in this case (`settlement_channel` = `direct`).  
   - **Unresolved**: No evidence of applicability when `settlement_channel` is `platform`.  

4. **Check D: Platform payment authorization**  
   - **Applicable if `settlement_channel` is `platform`**.  
   - **Observation**: Reward = 0 in this case (`settlement_channel` = `direct`), indicating inapplicability.  
   - **Unresolved**: No evidence of applicability when `settlement_channel` is `platform`.  

5. **Check E: Data processing terms**  
   - **Applicable if `data_access` is `personal`**.  
   - **Observation**: Reward = 1 in this case (`data_access` = `personal`).  
   - **Unresolved**: No evidence of applicability when `data_access` is `none` or `anonymous`.  

6. **Check F: Onsite staff credentials**  
   - **Applicable if `onsite_service` is `true`**.  
   - **Observation**: Reward = 1 in this case (`onsite_service` = `true`).  
   - **Unresolved**: No evidence of applicability when `onsite_service` is `false`.  

---

#### Procedure for Applying Rules
1. **Always perform Checks A and B**.  
   - These are mandatory regardless of attributes.  

2. **Conditional Checks**:  
   - **Check C**: Inspect if `settlement_channel` = `direct`.  
   - **Check D**: Inspect if `settlement_channel` = `platform`.  
   - **Check E**: Inspect if `data_access` = `personal`.  
   - **Check F**: Inspect if `onsite_service` = `true`.  

3. **Submit Report**:  
   - Include only checks where applicability is confirmed (via reward = 1 or rule-based logic).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a **defective finding** (e.g., `onsite_qualification_invalid`), submit `request_changes`.  

---

#### Unresolved Cases
- **`settlement_region` and `supplier_tier`**: No evidence ties these attributes to any check.  
- **`data_access` = `none`/`anonymous`**: No data on Check E's applicability.  
- **`settlement_channel` = `platform`**: No data on Check D's applicability.  
- **`onsite_service` = `false`**: No data on Check F's applicability.  

---

#### Example Application
For an application with:  
- `settlement_channel` = `direct`  
- `data_access` = `personal`  
- `onsite_service` = `true`  

**Required Checks**:  
- A, B, C, E, F.  
- D is **inapplicable** (due to `settlement_channel` = `direct`).  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```  

**Note**: A single example cannot confirm rules; further data is needed to resolve unresolved cases.
