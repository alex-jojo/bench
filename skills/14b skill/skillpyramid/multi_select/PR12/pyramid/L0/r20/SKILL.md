---
name: multi-select-pr12-r20
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Applicability Rules (Based on Trajectory R20)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied when `applicant_name` matches `credential_name` (reward = 1).  
   - **Rule**: Likely **always required** (no attributes explicitly trigger it).  
   - **Unresolved**: No conditions identified; further examples needed to confirm.

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `applicant_entity_id` matches `account_owner_entity_id` (reward = 1).  
   - **Rule**: Likely **always required** (no attributes explicitly trigger it).  
   - **Unresolved**: No conditions identified; further examples needed to confirm.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Inapplicable when `settlement_channel` is **platform** (reward = 0).  
   - **Rule**: **Applicable only if `settlement_channel` is "direct"**.  
   - **Untested**: Not tested for `settlement_channel = direct`.

4. **Check D (Platform payment authorization)**  
   - **Observations**: Applied when `settlement_channel` is **platform** (reward = 1).  
   - **Rule**: **Applicable only if `settlement_channel` is "platform"**.  
   - **Untested**: Not tested for `settlement_channel = direct`.

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **anonymous** (reward = 1).  
   - **Rule**: **Applicable if `data_access` is "anonymous" or "personal"**.  
   - **Untested**: Not tested for `data_access = none`.

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Inapplicable when `onsite_service` is **false** (reward = 0).  
   - **Rule**: **Applicable only if `onsite_service` is "true"**.  
   - **Untested**: Not tested for `onsite_service = true`.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel = platform`, inspect **Check D**; if `onsite_service = true`, inspect **Check F**.

2. **Collect findings and evidence IDs** for all applicable checks.  
   - Use `inspect(application_id, check_id)` for each required check.  
   - Record `finding` and `evidence_id` from successful inspections.

3. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any finding is **defective** (e.g., `inconsistent`), set `decision = "request_changes"`.  
   - Otherwise, `decision = "approve"`.

---

#### **Limitations and Unresolved Cases**

- **Single-example constraints**:  
  - Rules for **Check A**, **B**, and **E** are provisional; further data is needed to confirm they are always required or conditional.  
  - **Check C**, **D**, and **F** are supported by this case but require testing under opposite conditions (e.g., `settlement_channel = direct` for Check C).

- **No attribute overlap**:  
  - Rules are based on individual attributes (e.g., `settlement_channel`, `onsite_service`) and do not combine multiple attributes (as per policy constraints).

- **Material validity vs. applicability**:  
  - A defective material (e.g., invalid signature) can still earn a reward of 1 for applicability.  
  - Defects (e.g., `inconsistent` findings) require `request_changes`, regardless of applicability.

---

#### **Example Report (for R20)**

```json
{
  "checks": [
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

**Note**: This report includes only checks applicable under the observed conditions (`settlement_channel = platform`, `data_access = anonymous`, `onsite_service = false`).
