---
name: multi-select-pr03-r12
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules for Checks**  
Based on the observed trajectory (R12, step 1–4), the following rules are inferred for the checks, grounded in the application attributes and inspection outcomes:  

1. **Check E (Data processing terms):**  
   - **Applicability:** Required if `data_access` is `personal` **and** `supplier_tier` is `standard`.  
   - **Observation:** In the trajectory, `data_access` was `personal` and `supplier_tier` was `standard`, and the check was inspected (reward 1).  
   - **Untested Possibility:** Could also depend on `onsite_service` (e.g., `onsite_service` = `false` might trigger it).  
   - **Ruled Out:** Not dependent on `settlement_region` or `settlement_channel` in this case.  

2. **Check A (Entity identity):**  
   - **Applicability:** Required if `supplier_tier` is `standard`.  
   - **Observation:** The check was inspected (reward 1) for a `standard` tier application.  
   - **Untested Possibility:** Could also depend on `settlement_region` (e.g., `domestic` might trigger it).  
   - **Ruled Out:** Not dependent on `settlement_channel` or `onsite_service` in this case.  

3. **Check B (Account ownership):**  
   - **Applicability:** Required if `settlement_channel` is `direct`.  
   - **Observation:** The check was inspected (reward 1) for a `direct` settlement channel.  
   - **Untested Possibility:** Could also depend on `settlement_region` (e.g., `domestic` might trigger it).  
   - **Ruled Out:** Not dependent on `data_access` or `supplier_tier` in this case.  

#### **Other Checks (C, D, F):**  
- **Check C (Direct settlement documents):**  
  - **Observation:** Not inspected in this trajectory. Could depend on `settlement_region` (`domestic`) or `settlement_channel` (`direct`).  
  - **Unresolved:** No evidence to confirm or deny applicability.  

- **Check D (Platform payment authorization):**  
  - **Observation:** Not inspected. Could depend on `settlement_channel` (`direct` vs. `platform`).  
  - **Unresolved:** No evidence to confirm or deny applicability.  

- **Check F (Onsite staff credentials):**  
  - **Observation:** Not inspected. Could depend on `onsite_service` (`false` in this case).  
  - **Unresolved:** No evidence to confirm or deny applicability.  

#### **Procedure for Applying Rules**  
1. **Determine Applicable Checks:**  
   - For a new application, evaluate the five attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
   - Apply the inferred rules for checks E, A, and B based on their conditions.  
   - For other checks (C, D, F), use the unresolved conditions and inspect as needed.  

2. **Inspect and Submit Report:**  
   - Use `inspect` on all applicable checks, prioritizing those with confirmed rules (E, A, B).  
   - Collect findings and evidence IDs from successful inspections.  
   - Submit a report with findings for all applicable checks and a decision (`approve` or `request_changes`).  

#### **Unresolved Cases**  
- The applicability of checks C, D, and F remains undetermined due to lack of historical data.  
- The rules for E, A, and B are provisional and may require further validation with additional trajectories.  

#### **Citations**  
- **Trajectory R12:** Steps 1–4 show checks E, A, and B were inspected and found applicable for a `standard` tier, `personal` data access, and `direct` settlement channel.  

This skill preserves alternative explanations and distinguishes between tested rules and unresolved conditions.
