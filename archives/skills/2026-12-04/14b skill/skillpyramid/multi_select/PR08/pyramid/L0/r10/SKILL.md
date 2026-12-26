---
name: multi-select-pr08-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Rule**: Likely always required, but no attributes explicitly trigger it.  
   - **Unresolved**: Cannot confirm dependency on attributes (e.g., `data_access`, `supplier_tier`).  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Likely required when `onsite_service = true` (as in this case).  
   - **Unresolved**: Not confirmed if `supplier_tier` or other attributes also influence this.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inapplicable (reward=0).  
   - **Rule**: Required **only when** `settlement_channel = direct`.  
   - **Evidence**: This case used `platform`, so the check was not required.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Required **when** `settlement_channel = platform`.  
   - **Evidence**: This case used `platform`, so the check was required.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Required **when** `data_access ≠ none` (e.g., `anonymous` or `personal`).  
   - **Evidence**: This case used `anonymous`, so the check was required.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Required **when** `onsite_service = true`.  
   - **Evidence**: This case had `onsite_service = true`, so the check was required.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select checks** based on attributes:  
   - **Always apply**: Check A (tentative).  
   - **Apply if**:  
     - Check B: `onsite_service = true`  
     - Check C: `settlement_channel = direct`  
     - Check D: `settlement_channel = platform`  
     - Check E: `data_access ≠ none`  
     - Check F: `onsite_service = true`  

3. **Inspect selected checks** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs.  
   - **Decision**: `approve` if all applicable checks are `consistent`.  
   - **Decision**: `request_changes` if any applicable check is `defective`.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed; requires more data.  
- **Check B**: Unclear if `supplier_tier` or other attributes influence applicability.  

#### **Citations**
- **Trajectory R10**:  
  - Check C: `settlement_channel = platform` → reward=0 (inapplicable).  
  - Check D: `settlement_channel = platform` → reward=1 (applied).  
  - Check E: `data_access = anonymous` → reward=1 (applied).  
  - Check F: `onsite_service = true` → reward=1 (applied).  

**Note**: These rules are provisional and derived from a single trajectory. Additional data is needed to confirm dependencies for Check A and Check B.
