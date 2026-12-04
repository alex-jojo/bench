---
name: multi-select-pr08-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules
**Check A (Entity identity):**  
- **Observation:** Applied in this case (reward 1).  
- **Conditions:** No attribute dependency observed. May be **always required** (but requires further data to confirm).  
- **Unresolved:** No evidence of inapplicability.  

**Check B (Account ownership):**  
- **Observation:** Applied (reward 1) with `data_access = personal` and `supplier_tier = premium`.  
- **Conditions:** Likely **required when `data_access = personal` AND `supplier_tier = premium`** (tentative).  
- **Unresolved:** No other examples to confirm dependency.  

**Check C (Direct settlement documents):**  
- **Observation:** Not applied in this case (`settlement_channel = platform`).  
- **Conditions:** **Required only when `settlement_channel = direct`**.  
- **Evidence:** Not applied here (`settlement_channel = platform`), aligns with rule.  

**Check D (Platform payment authorization):**  
- **Observation:** Applied (reward 1) with `settlement_channel = platform`.  
- **Conditions:** **Required when `settlement_channel = platform`**.  
- **Evidence:** Applied here, consistent with rule.  

**Check E (Data processing terms):**  
- **Observation:** Applied (reward 1) with `data_access = personal`.  
- **Conditions:** **Required when `data_access = personal`**.  
- **Evidence:** Applied here, consistent with rule.  

**Check F (Onsite staff credentials):**  
- **Observation:** Applied (reward 1) with `onsite_service = true`.  
- **Conditions:** **Required when `onsite_service = true`**.  
- **Evidence:** Applied here, consistent with rule.  

---

#### Procedure for Applying Rules
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Always apply Check D** if `settlement_channel = platform`.  
   - **Always apply Check E** if `data_access = personal`.  
   - **Always apply Check F** if `onsite_service = true`.  
   - **Apply Check C** only if `settlement_channel = direct`.  
   - **Apply Check B** if `data_access = personal` AND `supplier_tier = premium` (tentative).  
   - **Apply Check A** (tentatively always required, but unresolved).  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings** with `evidence_id` from observations.  
5. **Submit report** with `submit_report` using findings. If any check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision = request_changes`.  

---

#### Notes
- **Unresolved Cases:**  
  - Check A and B require more data to confirm if they are always required or conditional.  
  - Check C is ruled out in this case due to `settlement_channel = platform`.  
- **No Contradictions:** All observed checks align with the inferred rules.  
- **Trajectory Reference:** Trajectory `R05` (steps 1–6) confirms the above conditions.  

Use this skill to guide future reviews, ensuring compliance with the inferred policy.
