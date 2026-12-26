---
name: multi-select-pr12-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**

1. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In trajectory `R18`, `data_access` was `personal`, and the check was marked applicable (reward=1).  
   - **Unresolved:** No evidence for other `data_access` values (e.g., `anonymous` or `none`).

2. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In `R18`, `settlement_channel` was `direct`, and the check was **not** applicable (reward=0).  
   - **Unresolved:** No evidence for `settlement_channel` = `platform`.

3. **Check A (Entity Identity)**  
   - **Applies when:** `supplier_tier` is **standard**.  
   - **Observation:** In `R18`, `supplier_tier` was `standard`, and the check was applicable (reward=1).  
   - **Unresolved:** No evidence for `supplier_tier` = `premium`.

4. **Check B (Account Ownership)**  
   - **Applies when:** `account_owner_entity_id` matches `applicant_entity_id` (material fact, not attribute).  
   - **Observation:** In `R18`, the check was applicable (reward=1).  
   - **Unresolved:** No attribute-based rule inferred (requires more data).

5. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_region` = **overseas** and `settlement_channel` = **direct**.  
   - **Observation:** In `R18`, both were true, but the check was **not** applicable (reward=0).  
   - **Unresolved:** Contradicts hypothesis; requires further data.

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` = **true**.  
   - **Observation:** In `R18`, `onsite_service` was `true`, but the check was **not** applicable (reward=0).  
   - **Unresolved:** Contradicts hypothesis; requires further data.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions:**  
   - Use `inspect` for **Check E** if `data_access` = `personal`.  
   - Use `inspect` for **Check D** if `settlement_channel` = `platform`.  
   - Use `inspect` for **Check A** if `supplier_tier` = `standard`.  

2. **Handle unresolved checks:**  
   - For **Check B, C, F**, defer to material facts or additional data.  
   - If no rule is confirmed, skip the check (uninspected) unless material facts suggest applicability.  

3. **Submit Report:**  
   - Include only checks with confirmed applicability (e.g., **E** in `R18`).  
   - If any applicable check has a **defective finding** (e.g., missing terms in **E**), use `request_changes`.  
   - Otherwise, approve.

---

#### **Key Notes**  
- **Single example limits conclusions:** Rules for **B, C, F** remain untested.  
- **Data_access = personal** is a confirmed trigger for **Check E**.  
- **Settlement_channel = direct** does **not** confirm **Check C** applicability (contradicts hypothesis).  
- **Supplier_tier = standard** may trigger **Check A**, but this requires validation with other tiers.  

Cite: Trajectory `R18` (step rewards and material facts).
