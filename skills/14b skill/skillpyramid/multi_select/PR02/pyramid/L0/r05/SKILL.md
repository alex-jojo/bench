---
name: multi-select-pr02-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R05)**

1. **Check A (Entity identity):**  
   - **Applicable in this case.**  
   - **Observation:** Reward = 1 (applies).  
   - **Public attributes:** `supplier_tier = premium`, `data_access = none`, `onsite_service = false`.  
   - **Unresolved conditions:** No clear dependency on public attributes. May always apply or depend on unobserved factors (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership):**  
   - **Applicable in this case.**  
   - **Observation:** Reward = 1 (applies).  
   - **Public attributes:** `settlement_region = domestic`, `settlement_channel = direct`.  
   - **Hypothesized rule:** Required when `settlement_region = domestic` **and** `settlement_channel = direct`.  
   - **Unresolved:** Need more data to confirm dependency on these attributes.  

3. **Check C (Direct settlement documents):**  
   - **Inapplicable in this case.**  
   - **Observation:** Reward = 0 (does not apply).  
   - **Public attributes:** `settlement_channel = direct`.  
   - **Unresolved possibility:** May apply under different conditions (e.g., if `settlement_channel = platform`).  

4. **Checks D, E, F:**  
   - **Not inspected in this trajectory.**  
   - **Unresolved:** No evidence to determine applicability or conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - **Check A:** Always inspect (no clear dependency observed).  
   - **Check B:** Inspect if `settlement_region = domestic` **and** `settlement_channel = direct`.  
   - **Check C:** Skip if `settlement_channel = direct` (based on this case).  

2. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., A and B here).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., `account_owner_mismatch`), decide `request_changes`.  

---

#### **Unresolved Cases**
- **Check A:** Dependency on attributes (e.g., `supplier_tier`, `data_access`) is unclear.  
- **Check C:** May apply under `settlement_channel = platform` (not tested here).  
- **Checks D, E, F:** No observations to infer rules.  

**Cite:** Trajectory R05, steps 1–4.
