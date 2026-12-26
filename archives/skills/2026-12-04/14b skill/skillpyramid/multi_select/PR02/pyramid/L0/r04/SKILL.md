---
name: multi-select-pr02-r04
description: |
  Provisional Skill: Supplier Review Check Applicability Rules (Based on Trajectory R04)
---

### Provisional Skill: Supplier Review Check Applicability Rules (Based on Trajectory R04)

#### **Applicability Rules for Each Check**
1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: Applied in this case (`supplier_tier: premium`).  
   - **Evidence**: Reward = 1 for first inspection.  

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel` is **platform** **and** `data_access` is **anonymous**.  
   - **Observation**: Applied in this case (`settlement_channel: platform`, `data_access: anonymous`).  
   - **Evidence**: Reward = 1 for first inspection.  

3. **Check C (Direct settlement documents)**  
   - **Unresolved**: No inspection or reward data in this trajectory.  
   - **Possibility**: May depend on `settlement_region` being **domestic** or `settlement_channel` being **direct**.  
   - **Note**: Requires further data to confirm.  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in this case (`settlement_channel: platform`).  
   - **Evidence**: Reward = 1 for first inspection.  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: **Did not apply** in this case (`data_access: anonymous`).  
   - **Evidence**: Reward = 0 for first inspection.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Applied in this case (`onsite_service: true`).  
   - **Evidence**: Reward = 1 for first inspection.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Map checks to conditions**:  
   - Use the above rules to determine which checks are applicable.  
   - Example: If `onsite_service: true`, inspect **Check F**.  

3. **Inspect applicable checks** using `inspect(application_id, check_id)`.  
   - Record findings and evidence IDs.  

4. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - **Decision**: `approve` if all findings are consistent; `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Check C**: No data in this trajectory. Cannot confirm conditions.  
- **Check A**: Only one example (`supplier_tier: premium`). Need more data to confirm if this is the sole condition.  
- **Check E**: Only one example (`data_access: anonymous`). Need more data to confirm if `personal` is the sole trigger.  

---

#### **Key Constraints**
- **No check is always/never required**; all depend on attribute combinations.  
- **Material validity** (e.g., defective credentials) does not affect applicability.  
- **Reward = 0** on first inspection **only confirms inapplicability** for that check.  

**Cite**: Trajectory R04, steps 1–5 (rewards and facts).
