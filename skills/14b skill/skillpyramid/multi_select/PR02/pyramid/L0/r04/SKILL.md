---
name: multi-select-pr02-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check applies based on the following conditions, derived from the observed trajectory **R04**:

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Always required?  
   - **Uncertainty**: No attribute directly links to this check. The reward was 1, but the rule is untested.  
   - **Unresolved**: Cannot confirm dependency on attributes; may always apply.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Likely required when `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R04 had `settlement_region = overseas` and `settlement_channel = platform`.  
   - **Unresolved**: No other examples to confirm this dependency.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected.  
   - **Unresolved**: No evidence for applicability. May depend on `settlement_channel = direct` or other attributes.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Required when `settlement_channel = platform`.  
   - **Evidence**: Trajectory R04 used `platform` as the settlement channel.  
   - **Confirmed**: Applicable if `settlement_channel` is platform.

5. **Check E (Data processing terms)**  
   - **Observation**: Did not apply (reward 0).  
   - **Rule**: Required when `data_access = personal`.  
   - **Evidence**: Trajectory R04 had `data_access = anonymous` (no reward).  
   - **Unresolved**: Not tested for `data_access = personal`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Required when `onsite_service = true`.  
   - **Evidence**: Trajectory R04 had `onsite_service = true`.  
   - **Confirmed**: Applicable if `onsite_service` is true.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** based on the rules:  
   - **Always apply**: Check A (unconfirmed), Check F (if `onsite_service = true`).  
   - **Conditional apply**:  
     - Check D if `settlement_channel = platform`.  
     - Check E if `data_access = personal`.  
     - Check B if `settlement_region = overseas` and `settlement_channel = platform`.  
     - Check C is untested; skip unless `settlement_channel = direct`.

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs, using `submit_report`.  
   - If any finding is **defective** (e.g., `onsite_qualification_invalid`), set decision to `request_changes`.  
   - Otherwise, approve.

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: Rule based on `settlement_region` and `settlement_channel` is speculative.  
- **Check C**: No evidence of applicability.  
- **Check E**: Rule depends on `data_access = personal` (untested).  

**Note**: A single trajectory cannot confirm universal rules. Repeated testing is required to validate these conditions.
