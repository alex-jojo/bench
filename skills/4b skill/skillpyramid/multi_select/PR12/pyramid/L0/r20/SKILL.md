---
name: multi-select-pr12-r20
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Applicable Checks and Conditions:**

1. **Check A (Entity Identity):**  
   - **Applicable when** `supplier_tier` is `standard`.  
   - **Observation:** In the given application (`supplier_tier: standard`), Check A was successfully inspected (reward 1), with findings consistent.  
   - **Unresolved:** No evidence rules out applicability for other tiers.  

2. **Check B (Account Ownership):**  
   - **Applicable when** `supplier_tier` is `standard`.  
   - **Observation:** In the given application, Check B was successfully inspected (reward 1), with findings consistent.  
   - **Unresolved:** No evidence rules out applicability for other tiers.  

3. **Check D (Platform Payment Authorization):**  
   - **Applicable when** `settlement_channel` is `platform`.  
   - **Observation:** In the given application (`settlement_channel: platform`), Check D was successfully inspected (reward 1), with findings consistent.  
   - **Unresolved:** No evidence rules out applicability for other channels.  

4. **Check E (Data Processing Terms):**  
   - **Applicable when** `data_access` is `anonymous`.  
   - **Observation:** In the given application (`data_access: anonymous`), Check E was successfully inspected (reward 1), with findings consistent.  
   - **Unresolved:** No evidence rules out applicability for other access levels.  

5. **Check C (Direct Settlement Documents):**  
   - **Not applicable in this case** (reward 0).  
   - **Observation:** The application’s `settlement_channel` is `platform`, not `domestic`, which may rule out applicability for `settlement_region: domestic`.  
   - **Untested Possibility:** Could be applicable if `settlement_region` is `domestic` (e.g., in a different application).  

6. **Check F (Onsite Staff Credentials):**  
   - **Not applicable in this case** (reward 0).  
   - **Observation:** The application’s `onsite_service` is `false`, which may rule out applicability for `onsite_service: true`.  
   - **Untested Possibility:** Could be applicable if `onsite_service` is `true` (e.g., in a different application).  

**Key Inferences:**  
- **Always Required:** Checks A, B, D, and E are required when their respective public attributes (`supplier_tier`, `settlement_channel`, `data_access`) match the application’s values.  
- **Never Required:** No definitive rules exclude checks C and F in this context.  
- **Unresolved Cases:** Checks C and F may apply in other scenarios (e.g., `settlement_region: domestic` or `onsite_service: true`).  

**Procedure for New Applications:**  
1. Inspect checks based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. Apply checks A, B, D, E if their attributes match the application’s values.  
3. Re-inspect checks C and F if the application’s attributes differ from the current case.  
4. Submit a report with findings and evidence IDs from successful inspections, and decide `approve` if all checks are consistent.  

**Citations:**  
- Trajectory ID: `R20`, Step 1–7.  
- Observations: Rewards for checks A, B, D, E were 1 (applicable); C and F were 0 (untested).
