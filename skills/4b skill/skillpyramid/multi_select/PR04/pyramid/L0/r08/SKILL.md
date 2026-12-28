---
name: multi-select-pr04-r08
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Check F (Onsite staff credentials)** is applicable **when `onsite_service` is true**. This is determined by the observation that in the recorded episode, `onsite_service` was set to `true`, and Check F was successfully inspected (reward 1) with a consistent finding. The check verifies the validity of onsite staff credentials, which aligns with the `onsite_service` attribute.  

---

### Applicability Rules:  
1. **Check F**:  
   - **Condition**: `onsite_service` is `true`.  
   - **Evidence**: In the trajectory (step 2), `onsite_service` was `true`, and Check F was applied with a consistent result.  
   - **Untested Possibility**: If `onsite_service` were `false`, would Check F still apply? The evidence does not address this, so it remains unresolved.  

2. **Check A (Entity identity)**:  
   - **Condition**: Not explicitly tied to a public attribute. The check was applied and found consistent, but the policy allows checks to depend on at most two attributes. No clear attribute linkage is evident in this case.  
   - **Untested Possibility**: The check may apply universally or depend on attributes not observed in this episode (e.g., `supplier_tier`).  

3. **Check B (Account ownership)**:  
   - **Condition**: Not explicitly tied to a public attribute. The check was applied and found consistent, but no attribute (e.g., `settlement_region`, `data_access`) is directly linked to its applicability.  
   - **Untested Possibility**: The check may apply universally or depend on attributes not observed in this episode.  

---

### Unresolved Cases:  
- **Check A and B**: No clear attribute-based rule is established from this single episode. Their applicability could depend on factors not observed (e.g., `supplier_tier` or `data_access`).  
- **Check C (Direct settlement documents)**: Not inspected in this episode. Its applicability may depend on `settlement_channel` (direct) or `settlement_region` (domestic), but this is unconfirmed.  
- **Check D (Platform payment authorization)**: Not inspected. Its applicability may depend on `settlement_channel` (direct vs. platform), but this is unconfirmed.  
- **Check E (Data processing terms)**: Not inspected. Its applicability may depend on `data_access` (none, anonymous, or personal), but this is unconfirmed.  

---

### Report Procedure:  
For a new application, inspect all checks (A–F) based on the following rules:  
- **Check F**: Inspect if `onsite_service` is `true`.  
- **Other checks (A, B, C, D, E)**: Inspect if their applicability depends on any of the five public attributes (e.g., `settlement_channel`, `data_access`, `supplier_tier`).  
- **Submit a report** with findings and evidence IDs from successful inspections. If any finding is defective, use `request_changes`; otherwise, use `approve`.  

**Note**: This skill is based on the recorded trajectory and may require further evidence to confirm broader rules.
