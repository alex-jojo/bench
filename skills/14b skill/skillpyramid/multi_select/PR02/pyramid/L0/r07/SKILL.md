---
name: multi-select-pr02-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**  
1. **Check A (Entity identity)**  
   - **Observations**: Applied when `data_access` is **personal** and `supplier_tier` is **premium** (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could also depend on other attributes or be always required.  

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (reward = 1).  
   - **Unresolved**: No evidence for other tiers. May depend on `supplier_tier` or other attributes.  

3. **Check C (Direct settlement documents)**  
   - **Observations**: Did **not** apply when `settlement_channel` is **direct** and `settlement_region` is **domestic** (reward = 0).  
   - **Unresolved**: Could apply when `settlement_region` is **overseas** (hypothesis), but untested.  

4. **Check D (Platform payment authorization)**  
   - **Observations**: Did **not** apply when `settlement_channel` is **direct** (reward = 0).  
   - **Unresolved**: Likely applies when `settlement_channel` is **platform**, but untested.  

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **personal** (reward = 1).  
   - **Unresolved**: No evidence for other `data_access` values. May depend solely on `data_access`.  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Did **not** apply when `onsite_service` is **false** (reward = 0).  
   - **Unresolved**: Likely applies when `onsite_service` is **true**, but untested.  

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Map checks to attributes**:  
   - **Check A**: If `data_access` = **personal** AND `supplier_tier` = **premium**, inspect.  
   - **Check B**: If `supplier_tier` = **premium**, inspect.  
   - **Check C**: If `settlement_channel` = **direct** AND `settlement_region` = **overseas**, inspect.  
   - **Check D**: If `settlement_channel` = **platform**, inspect.  
   - **Check E**: If `data_access` = **personal**, inspect.  
   - **Check F**: If `onsite_service` = **true**, inspect.  

3. **Submit report**:  
   - Include only checks with confirmed applicability.  
   - Use findings and evidence IDs from inspections.  
   - If any check has a **defective finding** (e.g., `data_terms_missing`), decide `request_changes`.  

---

#### **Caveats**  
- **Single-example limitations**: Rules are provisional. For example, Check A’s dependency on `data_access` and `supplier_tier` requires confirmation.  
- **Untested possibilities**:  
  - Check C might apply under other conditions (e.g., `settlement_region` = **overseas**).  
  - Check B may not depend solely on `supplier_tier`.  
- **Alternative explanations**: Reward = 0 could indicate inapplicability, a defective material, or repeated inspection.  

**Trajectory Reference**: Trajectory R07 (steps 1–6) confirms the above observations. Further data is required to validate or refine these rules.
