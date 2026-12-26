---
name: multi-select-pr09-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules
From **trajectory R05**, the following checks were successfully inspected and marked as applicable (reward = 1) for the application with attributes:
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Check A (Entity identity):**  
- **Applicable** in this case.  
- **Observation:** The check compared `applicant_name` (from the application) with `credential_name` (from the material). While the public attributes do not include these fields directly, the check was required.  
- **Unresolved:** No explicit dependency on public attributes is evident. Further data is needed to determine if this check is always required or tied to specific attributes (e.g., `supplier_tier`).  

**Check B (Account ownership):**  
- **Applicable** in this case.  
- **Observation:** The check compared `applicant_entity_id` with `account_owner_entity_id`. The public attributes do not include these IDs, but the check was required.  
- **Unresolved:** No clear dependency on public attributes. May be required for all applications or tied to `supplier_tier` (premium in this case).  

**Check F (Onsite staff credentials):**  
- **Applicable** in this case.  
- **Observation:** The check verified staff credentials when `onsite_service` is `true`.  
- **Supported Rule:** This check is required **if** `onsite_service` is `true`.  
- **Evidence:** Trajectory R05 step 1 (`onsite_service`: true) → Check F was required.  

#### Untested Possibilities and Ruled-Out Cases
**Untested Checks:**  
- **Check C (Direct settlement documents):** Not inspected.  
  - **Possibility:** Required if `settlement_channel` is `direct` (not the case here).  
  - **Unresolved:** No evidence for applicability when `settlement_channel` is `platform`.  

- **Check D (Platform payment authorization):** Not inspected.  
  - **Possibility:** Required if `settlement_channel` is `platform` (true in this case).  
  - **Unresolved:** No evidence for applicability in this scenario.  

- **Check E (Data processing terms):** Not inspected.  
  - **Possibility:** Required if `data_access` is `personal` (not the case here).  
  - **Unresolved:** No evidence for applicability when `data_access` is `anonymous`.  

**Ruled-Out Cases:**  
- None. All checks (A, B, F) were applicable in this case, but their dependency on public attributes remains unconfirmed due to limited data.  

#### Procedure for Applying Rules
1. **Check F (Onsite staff credentials):**  
   - **Condition:** If `onsite_service` is `true`, inspect this check.  
   - **Example:** In R05, `onsite_service` was `true` → Check F was required.  

2. **Check A and B:**  
   - **Condition:** No confirmed dependency on public attributes. Inspect these checks for all applications unless ruled out by future data.  

3. **Other Checks (C, D, E):**  
   - **Condition:** Inspect if their respective attributes are present:  
     - **C:** If `settlement_channel` is `direct`.  
     - **D:** If `settlement_channel` is `platform`.  
     - **E:** If `data_access` is `personal`.  

#### Reporting
- Include **only applicable checks** in the report (e.g., A, B, F in R05).  
- Use findings and evidence IDs from successful inspections.  
- If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, approve.  

#### Notes
- **No always/never rules** are established from this single example.  
- **Preserve alternative explanations** for checks A and B until more data is available.  
- **Cite trajectory R05** for observed applicability of A, B, and F.
