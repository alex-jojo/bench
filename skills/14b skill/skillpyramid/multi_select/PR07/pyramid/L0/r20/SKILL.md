---
name: multi-select-pr07-r20
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### Applicability Rules from Observed Trajectory (R20)
- **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform** (observed in R20, step 1).  
  - **Evidence**: `settlement_channel: platform` → Check D was inspected and found consistent.  
  - **Unresolved**: Whether this rule holds for other `settlement_channel` values (e.g., direct) is untested.  

- **Check E (Data processing terms)** applies when `data_access` is **anonymous** (observed in R20, step 2).  
  - **Evidence**: `data_access: anonymous` → Check E was inspected and found consistent.  
  - **Unresolved**: Whether this rule extends to `data_access: personal` or `none` is untested.  

- **Check A (Entity identity)** and **Check B (Account ownership)** were inspected but their conditions are **unresolved** due to lack of contrasting examples.  
  - **Observation**: Both checks passed in R20, but their applicability cannot be tied to any attributes (e.g., `supplier_name`, `account_owner_entity_id`) as these are not explicitly defined in the application profile.  

#### Untested Possibilities vs. Ruled-Out Conditions
- **Untested**:  
  - Whether checks A/B are required for all applications (e.g., always required).  
  - Whether Check E applies when `data_access: personal` or `none`.  
  - Whether Check D applies when `settlement_channel: direct`.  

- **Ruled Out**:  
  - No evidence supports that checks C (Direct settlement documents) or F (Onsite staff credentials) are required in this case.  
    - **Check C**: `settlement_region: domestic` and `settlement_channel: platform` → No inspection or reward for Check C in R20.  
    - **Check F**: `onsite_service: false` → No inspection or reward for Check F in R20.  

#### Procedure for Future Applications
1. **Inspect Check D** if `settlement_channel` is **platform**.  
2. **Inspect Check E** if `data_access` is **anonymous**.  
3. **Inspect Checks A/B** if entity identity or account ownership attributes are explicitly provided (unconfirmed rule).  
4. **Skip Checks C/F** unless `settlement_channel: direct` or `onsite_service: true`.  
5. **Submit report** with findings for applicable checks. Use `approve` if all findings are consistent; otherwise, `request_changes`.  

#### Notes
- This skill is **provisional** and based on a single trajectory (R20).  
- **No general rules** (always/never) can be inferred from limited data.  
- Further testing is required to validate conditions for Checks A/B/C/F.  

---  
**Cited Trajectory**: R20 (steps 1–5, outcome: task_success).
