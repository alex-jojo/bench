---
name: multi-select-pr01-r16
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Environment:** PR01_multi_v1  
**Target:** Determine which checks (A–F) apply to a supplier application based on public attributes.  
**Observations from Trajectory R16 (Application P1):**

#### **Confirmed Applicability Rules**
1. **Check D (Platform payment authorization)** applies **when `settlement_channel` is `platform`**.  
   - Observed in R16: `settlement_channel = platform` → reward = 1.  
   - Evidence: `evidence_id = V3`, `finding = consistent`.  

2. **Check F (Onsite staff credentials)** applies **when `onsite_service` is `true`**.  
   - Observed in R16: `onsite_service = false` → reward = 0 (inapplicable).  
   - Unresolved: No example where `onsite_service = true` and check F is inspected.  

3. **Check B (Account ownership)** applies **regardless of attributes** (tentative).  
   - Observed in R16: reward = 1 (applies) even though `account_owner_entity_id ≠ applicant_entity_id`.  
   - Unresolved: No evidence of when it might be inapplicable.  

#### **Unconfirmed or Unresolved Conditions**
- **Check A (Entity identity):** No attribute pattern discernible.  
  - Observed in R16: reward = 1 (applies), but no attribute change or failure case.  
- **Check C (Direct settlement documents):** Likely applies when `settlement_channel = direct` (inferred from name), but untested.  
  - Not inspected in R16 (`settlement_channel = platform`).  
- **Check E (Data processing terms):** Likely applies when `data_access ≠ none` (inferred from name), but untested.  
  - Not inspected in R16 (`data_access = none`).  

#### **Procedure for New Applications**
1. **Inspect checks based on attributes:**  
   - **Check D** if `settlement_channel = platform`.  
   - **Check F** if `onsite_service = true`.  
   - **Check B** always (tentative).  
   - **Check C** if `settlement_channel = direct`.  
   - **Check E** if `data_access = anonymous` or `personal`.  
   - **Check A** always (tentative, but unresolved).  

2. **Report findings:**  
   - Include only checks with reward = 1 (applies) or defective findings.  
   - Use `request_changes` if any check has a defective finding (e.g., `account_owner_mismatch`).  

3. **Reserve calls:**  
   - Submit report after inspecting all applicable checks.  

#### **Unresolved Cases**
- **Check A and B:** No evidence of inapplicability.  
- **Check C and E:** No examples where their conditions are met.  
- **Check F:** No example where `onsite_service = true` and the check is inspected.  

**Cited Trajectory:** R16, steps 1–5.  
**Note:** This skill is provisional. Additional trajectories are needed to confirm rules for checks A, B, C, E, and F.
