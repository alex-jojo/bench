---
name: multi-select-pr12-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory**
Based on **trajectory R08** (application P1), the following checks were inspected and rewarded (1) as applicable:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: The check was applied successfully for application P1, where `settlement_channel` was explicitly `"direct"`.  
   - **Evidence**: `observation.facts` included document validity, issuer verification, and certificate number.  
   - **Conclusion**: This rule is **confirmed** by the trajectory.

2. **Checks A, B, D, E, F**  
   - **No definitive conditions** could be inferred from this trajectory.  
   - **Check A (Entity identity)** was applied, but the supplier's name (`supplier_name`) is not a public attribute. The check's condition may depend on other attributes (e.g., `data_access` or `supplier_tier`), but no evidence is available here.  
   - **Check B (Account ownership)** was applied, but the `supplier_tier` was `"standard"` in this case. No other attributes or scenarios are provided to infer its condition.  
   - **Checks D, E, F** were not inspected in this trajectory, so their conditions remain **unresolved**.

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Untested**:  
  - Whether `supplier_tier == "premium"` affects checks B, E, or F.  
  - Whether `data_access == "personal"` triggers Check E.  
  - Whether `onsite_service == true` requires Check F.  

- **Ruled Out**:  
  - No evidence suggests that `settlement_channel == "platform"` would apply Check C (it was applied only for `"direct"`).  
  - No evidence indicates that `settlement_region` affects any check in this trajectory.

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel == "direct"` (confirmed rule).  
2. **Inspect other checks (A, B, D, E, F)** only if additional evidence links them to public attributes (e.g., `supplier_tier`, `data_access`, `onsite_service`).  
3. **Report only applicable checks** with their findings and evidence IDs.  
4. **Decision**:  
   - Use `approve` if all applicable checks are consistent.  
   - Use `request_changes` if any applicable check has a defective finding.  

---

#### **Unresolved Conditions**
- **Check A**: No public attribute (e.g., `supplier_name`, `data_access`) is explicitly tied to its applicability.  
- **Check B**: No attribute (e.g., `supplier_tier`, `settlement_region`) is confirmed to trigger it.  
- **Checks D, E, F**: No observations in this trajectory.  

> **Cite**: Trajectory R08 (steps 1–4) confirms Check C's rule. Other checks require further data.
