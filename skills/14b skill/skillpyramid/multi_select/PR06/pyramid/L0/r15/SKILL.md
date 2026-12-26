---
name: multi-select-pr06-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Each check's applicability is determined by the public attributes of the application. Rules are inferred from the trajectory **R15** and align with the policy constraints (at most two attributes per check).

---

**A: Entity identity**  
- **Applicable always** (no attribute dependency).  
- **Observation**: Inspected in R15 (reward = 1) with `supplier_name` matching `credential_name`.  
- **Unresolved**: No evidence of inapplicability.  

**B: Account ownership**  
- **Applicable always** (no attribute dependency).  
- **Observation**: Inspected in R15 (reward = 1) with `applicant_entity_id` mismatched to `account_owner_entity_id`.  
- **Unresolved**: No evidence of inapplicability.  

**C: Direct settlement documents**  
- **Applicable if `settlement_channel` is `direct`**.  
- **Observation**: Not inspected in R15 (`settlement_channel` = `platform`, reward = 0 if first inspected).  
- **Unresolved**: No evidence for `settlement_channel` = `direct`.  

**D: Platform payment authorization**  
- **Applicable if `settlement_channel` is `platform`**.  
- **Observation**: Inspected in R15 (reward = 1) with `authorized_entity_id` matching `applicant_entity_id`.  
- **Evidence**: `settlement_channel` = `platform` in R15.  

**E: Data processing terms**  
- **Applicable if `data_access` is `anonymous` or `personal`**.  
- **Observation**: Not inspected in R15 (`data_access` = `none`, reward = 0 if first inspected).  
- **Unresolved**: No evidence for `data_access` = `anonymous` or `personal`.  

**F: Onsite staff credentials**  
- **Applicable if `onsite_service` is `true`**.  
- **Observation**: Not inspected in R15 (`onsite_service` = `false`, reward = 0 if first inspected).  
- **Unresolved**: No evidence for `onsite_service` = `true`.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel` = `platform`, inspect **D**. If `onsite_service` = `true`, inspect **F**.  

2. **Submit report**:  
   - Include only checks that are applicable (based on rules).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch`), submit `request_changes`.  

3. **Preserve alternatives**:  
   - A single example (e.g., R15) cannot confirm or rule out broader conditions.  
   - For unresolved cases (e.g., **C**, **E**, **F**), defer to future observations.  

---

#### **Example Application**
For an application with:  
```json
{
  "settlement_channel": "platform",
  "data_access": "personal",
  "onsite_service": true
}
```  
**Required checks**:  
- **A**, **B** (always applicable).  
- **D** (`settlement_channel` = `platform`).  
- **E** (`data_access` = `personal`).  
- **F** (`onsite_service` = `true`).  

**C** is not required (`settlement_channel` ≠ `direct`).  

---

#### **Key Notes**
- **Zero-reward inspections** (e.g., first inspection of **C** in R15) indicate inapplicability for that check and application.  
- **Material defects** (e.g., `account_owner_mismatch`) do not negate applicability.  
- **Unresolved conditions** (e.g., **C**, **E**, **F**) require further data to confirm rules.  

Cite trajectory **R15** for confirmed rules (D, A, B).
