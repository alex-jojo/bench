---
name: multi-select-pr05-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
- **Check C (Direct settlement documents)** applies **if** `settlement_channel` is **direct**.  
  - **Evidence**: In trajectory **R04**, the application had `settlement_channel: direct`, and the first inspection of **C** received a **reward of 1**, confirming its applicability.  
  - **Observation**: The check was performed and found consistent, aligning with the rule that direct settlement requires document verification.

---

#### **Unresolved Applicability Conditions**
- **Check A (Entity identity)**:  
  - **Observation**: Applied in **R04** (reward 1), but no attributes explicitly link to its requirement.  
  - **Possibility**: May depend on `supplier_tier` or `onsite_service`, but **untested**.  
  - **Alternative**: Could be universally required, but this cannot be confirmed from one example.

- **Check B (Account ownership)**:  
  - **Observation**: Applied in **R04** (reward 1), but no attributes directly correlate.  
  - **Possibility**: May depend on `supplier_tier` or `onsite_service`, but **untested**.

- **Check E (Data processing terms)**:  
  - **Observation**: Not inspected in **R04**.  
  - **Possibility**: May depend on `data_access` (e.g., required if `data_access: personal`), but **untested**.

- **Check F (Onsite staff credentials)**:  
  - **Observation**: Not inspected in **R04**.  
  - **Possibility**: May depend on `onsite_service: true`, but **untested**.

---

#### **Policy Constraints**
- Each check applies based on **at most two** of the five attributes:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- **No check** is universally required or prohibited; all depend on attribute combinations.

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel: direct` (established rule).  
2. **Inspect other checks** (A, B, D, E, F) only if their attributes align with unresolved conditions (e.g., `onsite_service: true` for F, `data_access: personal` for E).  
3. **Avoid assuming** universal applicability for any check.  
4. **Submit a report** with findings for all inspected checks, and decide:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any defective material is found (e.g., inconsistent findings).  

---

#### **Caveats**
- **R04** provides **only one example**; rules inferred here may not generalize.  
- **Unresolved checks** (A, B, D, E, F) require further data to confirm their conditions.  
- **Do not infer** always/never rules from single observations.
