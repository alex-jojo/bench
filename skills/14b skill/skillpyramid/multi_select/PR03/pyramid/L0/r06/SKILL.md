---
name: multi-select-pr03-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R06)**

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R06, `data_access` was "anonymous", and the check was required (reward=1). The finding indicated missing deletion terms, confirming the check was valid.  
   - **Unresolved**: No evidence yet for cases where `data_access` is "none".

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R06, `onsite_service` was true, and the check was required (reward=1). The finding was "consistent".  
   - **Unresolved**: No evidence yet for `onsite_service` = false.

3. **Check A (Entity identity)**  
   - **Observation**: Required in R06 (reward=1). No clear attribute dependency identified (e.g., `supplier_tier` was "premium", but this could be coincidental).  
   - **Unresolved**: No evidence to confirm or refute dependency on any attribute. May be always required.

4. **Check B (Account ownership)**  
   - **Observation**: Required in R06 (reward=1). No attribute dependency identified.  
   - **Unresolved**: No evidence to confirm or refute dependency on any attribute. May be always required.

5. **Checks C (Direct settlement documents) and D (Platform payment authorization)**  
   - **Unresolved**: Not inspected in R06. No evidence to determine applicability conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:
   - If `data_access` is not "none", inspect **Check E**.
   - If `onsite_service` is true, inspect **Check F**.
   - Always inspect **Checks A and B** (tentative, based on R06).
   - **Checks C and D** are unresolved; no conditions inferred.

2. **Submit report**:
   - Include only checks with confirmed applicability (e.g., E, F, A, B in R06).
   - Use findings and evidence IDs from inspections.
   - If any applicable check has a **defective finding** (e.g., "data_terms_missing"), submit `request_changes`.

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency confirmed. May require additional data to determine if they are always required or tied to other attributes (e.g., `supplier_tier`).
- **Checks C and D**: No applicability conditions inferred from R06. Need further examples to determine dependencies (e.g., `settlement_region` or `settlement_channel`).

---

#### **Citations**
- **R06**:  
  - Step 1: Check A (reward=1)  
  - Step 2: Check E (reward=1, `data_access`="anonymous")  
  - Step 3: Check B (reward=1)  
  - Step 4: Check F (reward=1, `onsite_service`=true)  
  - Step 5: Submit report with `request_changes` due to Check E's defect.
