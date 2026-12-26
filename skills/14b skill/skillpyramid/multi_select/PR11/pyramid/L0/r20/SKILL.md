---
name: multi-select-pr11-r20
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Supported Rules**
1. **Check F (Onsite Staff Credentials)** is **required when `onsite_service` is true**.  
   - **Evidence**: In trajectory R20, `onsite_service` was `true`, and the check was applied (reward 1).  
   - **Observation**: The check verified staff credentials (`employer_entity_id` and `qualification_valid`), aligning with the requirement for onsite service.  

2. **Check A (Entity Identity)** was applied in this case, but its applicability **cannot be determined** from the given attributes (`supplier_name` and `credential_name` are not part of the public attributes).  
   - **Unresolved**: No direct link to the five public attributes is evident. Requires further data to confirm dependencies.  

3. **Check B (Account Ownership)** was applied here, but its rule is **unresolved**.  
   - **Observation**: The check passed (`applicant_entity_id` matched `account_owner_entity_id`). However, no public attribute (e.g., `data_access`, `supplier_tier`) clearly explains its applicability.  

---

#### **Untested Possibilities**
- **Checks C, D, E** (Direct Settlement Documents, Platform Payment Authorization, Data Processing Terms) were **not inspected** in this trajectory.  
  - **Check C** might depend on `settlement_channel` (e.g., required for `direct` payments).  
  - **Check D** could relate to `settlement_channel` being `platform`.  
  - **Check E** may be required when `data_access` is `personal` or `anonymous` (not `none`, as in this case).  

---

#### **Excluded Possibilities**
- **No evidence** supports that checks depend on `supplier_tier` (`standard` or `premium`) in this trajectory.  
- **No checks** were triggered by `settlement_region` (`overseas`) or `data_access` (`none`).  

---

#### **Procedure for Future Applications**
1. **Inspect Check F** if `onsite_service` is `true`.  
2. **Inspect Check A** if entity identity verification is explicitly required (rule unresolved).  
3. **Inspect Checks B, C, D, E** based on additional attributes:  
   - **Check B**: If account ownership verification is explicitly required (rule unresolved).  
   - **Check C**: If `settlement_channel` is `direct`.  
   - **Check D**: If `settlement_channel` is `platform`.  
   - **Check E**: If `data_access` is `personal` or `anonymous`.  

---

#### **Caveats**
- **Single-trajectory limitations**: Rules for checks A, B, C, D, E remain unresolved due to insufficient data.  
- **No always/never rules**: A single example cannot establish universal applicability.  
- **Focus on `onsite_service`**: This is the only attribute definitively linked to a check (F) in this data.  

**Trajectory Reference**: R20 (steps 1–4).
