---
name: multi-select-pr11-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R07**
**Application Attributes:**
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: none  
- `onsite_service`: true  
- `supplier_tier`: premium  

---

#### **Confirmed Applicability (Evidence from Trajectory R07):**

1. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observation:** Reward = 1 (applies).  
   - **Evidence:** `onsite_service` is true → check F is required.  

2. **Check E (Data processing terms):**  
   - **Not applicable when:** `data_access` is **none**.  
   - **Observation:** Reward = 0 (does not apply).  
   - **Evidence:** `data_access` is none → check E is not required.  

3. **Check C (Direct settlement documents):**  
   - **Not applicable when:** `settlement_channel` is **platform**.  
   - **Observation:** Reward = 0 (does not apply).  
   - **Evidence:** `settlement_channel` is platform → check C is not required.  

---

#### **Unresolved Applicability (Need Further Data):**

1. **Check A (Entity identity):**  
   - **Observation:** Reward = 1 (applies).  
   - **Unclear dependency:** No public attributes directly correlate with this check (e.g., `supplier_name` vs. `credential_name` are not public attributes).  
   - **Possibility:** May always apply or depend on attributes like `supplier_tier` (premium) or `onsite_service` (true).  

2. **Check B (Account ownership):**  
   - **Observation:** Reward = 1 (applies).  
   - **Unclear dependency:** No public attributes (e.g., `applicant_entity_id` vs. `account_owner_entity_id`) are part of the public attributes.  
   - **Possibility:** May always apply or depend on `data_access` (none) or `supplier_tier` (premium).  

3. **Check D (Platform payment authorization):**  
   - **Observation:** Reward = 0 (does not apply).  
   - **Unclear dependency:** `settlement_channel` is platform, but check D was not required.  
   - **Possibility:** May apply only if `settlement_region` is domestic or `supplier_tier` is standard (not tested here).  

---

#### **Unruled-Out Possibilities:**
- **Check A/B:** Could apply if tied to `supplier_tier` (premium) or `onsite_service` (true).  
- **Check D:** Could apply if `settlement_region` is domestic or `supplier_tier` is standard (not tested in this case).  

---

#### **Procedure for New Applications:**
1. **Check F:** Always inspect if `onsite_service` is true.  
2. **Check E:** Skip if `data_access` is none.  
3. **Check C:** Skip if `settlement_channel` is platform.  
4. **Check A/B/D:** Inspect if unresolved dependencies (e.g., `supplier_tier`, `settlement_region`) match hypothetical conditions.  

**Decision Rule:**  
- Submit **approve** if all applicable checks are consistent.  
- Submit **request_changes** if any applicable check is defective (e.g., inconsistent findings).  

**Citations:**  
- Trajectory R07, steps 1–6 (rewards and evidence IDs V1–V6).  
- Public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

**Note:** This skill is provisional; further data is needed to resolve dependencies for checks A, B, and D.
