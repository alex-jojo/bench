---
name: multi-select-pr08-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R04)**

1. **Check A (Entity Identity)**  
   - **Observation**: Applied when `supplier_name` matches the credential's name (`"S1"`).  
   - **Rule Hypothesis**: Required when `supplier_name` is explicitly provided and matches the credential name.  
   - **Unresolved Conditions**: No evidence ties this to any of the five public attributes (e.g., `data_access`, `supplier_tier`). Further data needed to confirm dependency.  

2. **Check B (Account Ownership)**  
   - **Observation**: Applied when `applicant_entity_id` matches `account_owner_entity_id` (`"U1"`).  
   - **Rule Hypothesis**: Required regardless of public attributes (always required).  
   - **Unresolved Conditions**: No attribute linkage observed. Could be a universal check, but this single example cannot confirm.  

3. **Check D (Platform Payment Authorization)**  
   - **Observation**: Applied when `settlement_channel` is `"platform"`.  
   - **Rule Hypothesis**: Required if `settlement_channel` is `"platform"`.  
   - **Unresolved Conditions**: No other `settlement_channel` values tested. Could be conditional on `settlement_channel` and/or `supplier_tier`.  

4. **Checks C, E, F**  
   - **Status**: Uninspected in this trajectory.  
   - **Unresolved Conditions**: No evidence to infer applicability rules.  

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - **Check D**: Call `inspect(P1, D)` if `settlement_channel` is `"platform"`.  
   - **Check A**: Call `inspect(P1, A)` if `supplier_name` is provided and matches credential data.  
   - **Check B**: Call `inspect(P1, B)` universally (tentative).  

2. **Submit Report**:  
   - Include findings from applicable checks (e.g., A, B, D in R04).  
   - Use `submit_report` with `decision: "approve"` if all findings are `"consistent"`; otherwise, `request_changes`.  

3. **Handle Uncertainty**:  
   - For untested checks (C, E, F), defer to further inspections if attributes suggest relevance (e.g., `data_access: "personal"` for E).  

---

#### **Key Notes**  
- **Evidence**: Trajectory R04 confirms Check D applies when `settlement_channel: "platform"` (step 2).  
- **Limitations**: Single-example rules (e.g., Check B) are unproven. Avoid assuming "always/never" rules without additional data.  
- **Budget**: Prioritize inspections for attributes observed in this case (e.g., `settlement_channel`, `supplier_name`).  

**Cite**: Trajectory R04 (steps 1–4) for observed conditions.
