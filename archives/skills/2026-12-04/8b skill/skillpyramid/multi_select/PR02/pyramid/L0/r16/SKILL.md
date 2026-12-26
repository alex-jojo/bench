---
name: multi-select-pr02-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity identity)**  
   - **Applicable if**: No explicit attribute condition observed.  
   - **Observation**: Inspected and found applicable in the trajectory (reward 1).  
   - **Unresolved**: No clear attribute dependency identified. May require further testing.  

2. **Check B (Account ownership)**  
   - **Applicable if**: `supplier_tier` is **premium**.  
   - **Observation**: Inspected and found applicable in the trajectory (reward 1).  
   - **Evidence**: Supplier tier was `premium`.  

3. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel` is **direct**.  
   - **Observation**: Inspected and found applicable in the trajectory (reward 1).  
   - **Evidence**: Settlement channel was `direct`.  

4. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in the trajectory.  
   - **Possibility**: May depend on `settlement_channel` being `platform` or `settlement_region` being `overseas`.  
   - **Unresolved**: Requires further data to determine conditions.  

5. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access` is **personal**.  
   - **Observation**: Inspected and found applicable in the trajectory (reward 1).  
   - **Evidence**: Data access was `personal`.  

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in the trajectory.  
   - **Possibility**: May depend on `onsite_service` being `true` or `supplier_tier` being `standard`.  
   - **Unresolved**: Requires further data to determine conditions.  

---

#### **Procedure for Applying Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**:  
   - **Check A**: Always inspect (no attribute rule observed).  
   - **Check B**: Inspect if `supplier_tier` is `premium`.  
   - **Check C**: Inspect if `settlement_channel` is `direct`.  
   - **Check D**: Inspect if `settlement_channel` is `platform` or `settlement_region` is `overseas`.  
   - **Check E**: Inspect if `data_access` is `personal`.  
   - **Check F**: Inspect if `onsite_service` is `true` or `supplier_tier` is `standard`.  
3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs from inspections.  
   - Use `approve` if all findings are consistent; otherwise, request changes.  

---

#### **Unresolved Cases**
- **Check D and F**: No evidence from the trajectory to confirm their conditions.  
- **Check A**: No attribute dependency identified; may require further testing.  

#### **Citations**
- **Trajectory R16**:  
  - Step 1: Check E applied (reward 1) due to `data_access: personal`.  
  - Step 2: Check B applied (reward 1) with `supplier_tier: premium`.  
  - Step 3: Check C applied (reward 1) with `settlement_channel: direct`.  
  - Step 4: Check A applied (reward 1) with no attribute rule.  

This skill is provisional and must be validated against additional trajectories to confirm rules for untested checks.
