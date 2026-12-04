---
name: multi-select-pr09-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**
Based on the trajectory **R06**, the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applicable** when:  
     - *Unresolved condition*: No explicit attribute dependency observed in this trajectory.  
     - Observed as applicable for this application (supplier_tier: premium, data_access: none).  
   - **Evidence**: Reward 1 on first inspection (step 1).  
   - **Unresolved**: Requires additional data to confirm dependency on attributes like `supplier_tier` or others.

2. **Check B (Account ownership)**  
   - **Applicable** when:  
     - *Unresolved condition*: No explicit attribute dependency observed.  
     - Observed as applicable for this application (settlement_region: domestic, settlement_channel: platform).  
   - **Evidence**: Reward 1 on first inspection (step 2).  
   - **Unresolved**: Need more examples to determine if tied to `settlement_region` or other attributes.

3. **Check C (Direct settlement documents)**  
   - **Applicable** when:  
     - `settlement_channel` is **direct**.  
   - **Evidence**: Not inspected in this case (settlement_channel: platform).  
   - **Untested possibility**: If `settlement_channel` were direct, this check would be required.  
   - **Evidence rules out**: Not required for `platform` channel.

4. **Check D (Platform payment authorization)**  
   - **Applicable** when:  
     - `settlement_channel` is **platform**.  
   - **Evidence**: Reward 1 on first inspection (step 3).  
   - **Confirmed**: Directly tied to `settlement_channel: platform`.

5. **Check E (Data processing terms)**  
   - **Applicable** when:  
     - `data_access` is **personal** or **anonymous**.  
   - **Evidence**: Not inspected in this case (data_access: none).  
   - **Untested possibility**: If `data_access` were personal/anonymous, this check would be required.  
   - **Evidence rules out**: Not required for `none`.

6. **Check F (Onsite staff credentials)**  
   - **Applicable** when:  
     - `onsite_service` is **true**.  
   - **Evidence**: Not inspected in this case (onsite_service: false).  
   - **Untested possibility**: If `onsite_service` were true, this check would be required.  
   - **Evidence rules out**: Not required for `false`.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply rules**:  
   - **Check D**: Always required if `settlement_channel` is **platform**.  
   - **Check C**: Always required if `settlement_channel` is **direct**.  
   - **Check E**: Required if `data_access` is **personal** or **anonymous**.  
   - **Check F**: Required if `onsite_service` is **true**.  
   - **Check A/B**: Inspect if unresolved conditions exist (e.g., supplier_tier: premium, settlement_region: domestic).  

3. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use **approve** if all applicable checks are consistent; **request_changes** if any finding is defective.  

---

#### **Unresolved Cases**
- **Check A/B**: No attribute dependency confirmed. Requires additional data to determine if tied to `supplier_tier`, `settlement_region`, or other factors.  
- **Check E/F**: Untested possibilities remain for `data_access` (personal/anonymous) and `onsite_service` (true).  

**Cited Trajectory**: R06 (steps 1–4).  
**Note**: A single example cannot establish universal rules. Always validate with new data.
