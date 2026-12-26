---
name: multi-select-pr10-r18
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Observed Applicability Rules**
From trajectory **R18**, the following checks were **successfully inspected** and their applicability is **confirmed** based on the observed attributes:

1. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R18, `onsite_service: true` triggered this check (reward 1).  
   - **Unresolved**: No data on cases where `onsite_service: false` (e.g., does it become inapplicable?).

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Evidence**: In R18, `data_access: personal` triggered this check (reward 1).  
   - **Unresolved**: No data on `data_access: anonymous` or `none` (e.g., is this check never required in those cases?).

3. **Check A (Entity identity)**  
   - **Applicable**: Observed as required in R18 (reward 1).  
   - **Unresolved**: No attributes explicitly tied to this check. Could be **always required** or depend on attributes like `supplier_name` (not explicitly tested).

4. **Check B (Account ownership)**  
   - **Applicable**: Observed as required in R18 (reward 1).  
   - **Unresolved**: No attributes explicitly tied to this check. Could be **always required** or depend on attributes like `applicant_entity_id` (not explicitly tested).

---

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**  
  - **Possibility**: Required when `settlement_channel: direct`.  
  - **Not tested**: In R18, `settlement_channel: platform` (so not applicable). No other data exists to confirm or rule out this rule.

- **Check D (Platform payment authorization)**  
  - **Possibility**: Required when `settlement_channel: platform`.  
  - **Not tested**: In R18, `settlement_channel: platform` (so possibly applicable), but this check was **not inspected**. No evidence confirms or denies its applicability here.

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (per policy).  
- **No single example confirms universal rules** (e.g., "always required" or "never required").  
- **Material defects** (e.g., missing terms in Check E) do not negate applicability; they only affect the **finding**, not the **check's requirement**.

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true` → inspect **F**.  
   - If `data_access: personal` → inspect **E**.  
   - If `settlement_channel: direct` → inspect **C**.  
   - If `settlement_channel: platform` → inspect **D** (currently untested).  
   - Always inspect **A** and **B** (unconfirmed, but observed as required in R18).  

2. **Submit report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use `request_changes` if any finding is defective (e.g., Check E’s `data_terms_missing`).  
   - Reserve one final call for `submit_report`.

---

#### **Unresolved Cases**
- **Check A and B**: No attributes explicitly tied to their applicability.  
- **Check D**: Possibly required for `settlement_channel: platform`, but untested.  
- **Check C**: Possibly required for `settlement_channel: direct`, but untested.  

> **Note**: This skill is provisional. Additional trajectories are needed to confirm rules for **A, B, C, D** and resolve ambiguities in **Check E** (e.g., does it apply to `data_access: anonymous`?).
