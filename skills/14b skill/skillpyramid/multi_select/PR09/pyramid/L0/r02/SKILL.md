---
name: multi-select-pr09-r02
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Public Attributes)

1. **Check A (Entity identity)**  
   - **Observation**: Applied successfully (reward 1) in this case.  
   - **Public Attributes**: Not directly tied to any of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Unresolved**: No clear rule inferred. May require further data to determine dependency.

2. **Check B (Account ownership)**  
   - **Observation**: Applied successfully (reward 1) when `applicant_entity_id == account_owner_entity_id`.  
   - **Public Attributes**: Not directly tied to any of the five public attributes.  
   - **Unresolved**: No clear rule inferred. May require further data to determine dependency.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not applicable (reward 0) when `settlement_channel == "direct"`.  
   - **Rule**: **Applies only when `settlement_channel == "platform"`**.  
   - **Evidence**: Trajectory R02, step 2 (reward 0 for `settlement_channel == "direct"`).

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not applicable (reward 0) when `settlement_channel == "direct"`.  
   - **Rule**: **Applies only when `settlement_channel == "platform"`**.  
   - **Evidence**: Trajectory R02, step 3 (reward 0 for `settlement_channel == "direct"`).

5. **Check E (Data processing terms)**  
   - **Observation**: Applied successfully (reward 1) when `data_access == "personal"`.  
   - **Rule**: **Applies only when `data_access == "personal"`**.  
   - **Evidence**: Trajectory R02, step 5 (reward 1 for `data_access == "personal"`).

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not applicable (reward 0) when `onsite_service == false`.  
   - **Rule**: **Applies only when `onsite_service == true`**.  
   - **Evidence**: Trajectory R02, step 1 (reward 0 for `onsite_service == false`).

---

### Procedure for Applying Rules

1. **Inspect Checks Based on Public Attributes**:
   - **Check C**: Only if `settlement_channel == "platform"`.
   - **Check D**: Only if `settlement_channel == "platform"`.
   - **Check E**: Only if `data_access == "personal"`.
   - **Check F**: Only if `onsite_service == true`.

2. **Handle Unresolved Checks (A, B)**:
   - **Check A & B**: Always inspect if required by the review policy (no attribute-based rule inferred).  
   - **Note**: These checks may require additional data or context beyond the five public attributes.

3. **Submit Report**:
   - Include findings for all applicable checks (based on above rules).  
   - Use `approve` if all applicable checks are `consistent`.  
   - Use `request_changes` if any applicable check is `defective`.

---

### Key Observations

- **Confirmed Rules**:  
  - `settlement_channel == "platform"` → Check C and D apply.  
  - `data_access == "personal"` → Check E applies.  
  - `onsite_service == true` → Check F applies.

- **Unresolved Cases**:  
  - Check A and B may not depend on public attributes or require further data to define their conditions.  

- **Evidence**: Trajectory R02 (steps 1–6) provides the basis for confirmed rules.  

--- 

### Example Application

For a new application with:  
- `settlement_channel == "direct"`  
- `data_access == "personal"`  
- `onsite_service == false`  

**Required Checks**:  
- **Check E** (data_access == personal)  
- **Check F** (onsite_service == false → not applicable)  
- **Check C/D** (settlement_channel == direct → not applicable)  

**Report**:  
```json
{
  "checks": [
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```
