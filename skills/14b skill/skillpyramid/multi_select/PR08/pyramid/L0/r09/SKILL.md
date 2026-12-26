---
name: multi-select-pr08-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Confirmed Applicability Rules**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R09, `settlement_channel` was `"platform"`, and the check was applied (reward = 1).  
   - **Unresolved**: No other conditions tested (e.g., `settlement_region` or `supplier_tier`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In trajectory R09, `onsite_service` was `true`, and the check was applied (reward = 1).  
   - **Unresolved**: No other conditions tested (e.g., `data_access` or `supplier_tier`).

---

#### **Unresolved Applicability**
- **Check A (Entity identity)**:  
  - **Observed**: Applied in R09 with reward = 1, but no attributes (e.g., `supplier_tier`, `data_access`) were explicitly tied to its applicability.  
  - **Possibility**: May always apply or depend on attributes not tested (e.g., `supplier_name` matching `credential_name`).

- **Check B (Account ownership)**:  
  - **Observed**: Applied in R09 with reward = 1, but no attributes (e.g., `data_access`, `supplier_tier`) were linked to its applicability.  
  - **Possibility**: May always apply or depend on attributes not tested (e.g., `applicant_entity_id` matching `account_owner_entity_id`).

- **Check C (Direct settlement documents)**:  
  - **Unobserved**: Not inspected in R09.  
  - **Possibility**: May apply if `settlement_channel == "direct"` or `settlement_region == "domestic"`, but this remains untested.

- **Check E (Data processing terms)**:  
  - **Unobserved**: Not inspected in R09.  
  - **Possibility**: May apply if `data_access == "personal"` or `data_access == "anonymous"`, but this remains untested.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Always inspect **D** if `settlement_channel == "platform"`.  
   - Always inspect **F** if `onsite_service == true`.  
   - For other checks (A, B, C, E), inspect only if additional evidence or attributes (e.g., `data_access`, `supplier_tier`) suggest relevance.  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are consistent; otherwise, `request_changes`.  

3. **Preserve alternatives**:  
   - Do not assume checks A/B/C/E are always required or never required.  
   - Rely on future observations to refine rules for unresolved checks.  

---

#### **Caveats**
- A single trajectory (R09) cannot establish universal rules.  
- Untested conditions (e.g., `settlement_channel == "direct"`, `data_access == "personal"`) remain speculative.  
- Always verify checks independently, as applicability depends on attributes, not prior inspections.
