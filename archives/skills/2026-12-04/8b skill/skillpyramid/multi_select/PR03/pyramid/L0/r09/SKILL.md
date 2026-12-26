---
name: multi-select-pr03-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable always** (no observed dependency on attributes).  
   - **Observation**: Reward 1 in trajectory R09, indicating applicability regardless of other attributes.  

2. **Check B (Account ownership)**  
   - **Applicable if** `supplier_tier` is *premium*.  
   - **Observation**: Reward 1 in trajectory R09 (supplier_tier = premium).  

3. **Check C (Direct settlement documents)**  
   - **Unresolved**: No observations in trajectory R09.  
   - **Hypothesis**: Likely applicable if `settlement_channel` is *direct* (opposite of observed `platform`).  

4. **Check D (Platform payment authorization)**  
   - **Applicable if** `settlement_channel` is *platform*.  
   - **Observation**: Reward 1 in trajectory R09 (settlement_channel = platform).  

5. **Check E (Data processing terms)**  
   - **Unresolved**: No observations in trajectory R09.  
   - **Hypothesis**: Possibly applicable if `data_access` is *personal* (opposite of observed `none`).  

6. **Check F (Onsite staff credentials)**  
   - **Applicable if** `onsite_service` is *true*.  
   - **Observation**: Reward 0 in trajectory R09 (onsite_service = false), indicating inapplicability.  

---

#### **Procedure for Applying Rules**
1. **Inspect applicable checks** based on the above rules.  
2. **Prioritize checks** with clear dependencies (e.g., D, B, A) before unresolved ones (C, E).  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - **Approve** if all applicable checks pass (e.g., consistent findings).  
   - **Request changes** if any applicable check fails (e.g., defective material).  

---

#### **Unresolved Cases**
- **Check C**: Requires further data on `settlement_channel = direct`.  
- **Check E**: Requires further data on `data_access = personal`.  
- **Check F**: Confirmed inapplicable when `onsite_service = false`, but untested for `true`.  

---

#### **Key Observations**
- **Reward 0** for Check F in trajectory R09 confirms inapplicability when `onsite_service = false`.  
- **Reward 1** for Check D in trajectory R09 validates dependency on `settlement_channel = platform`.  
- **Reward 1** for Check B in trajectory R09 confirms dependency on `supplier_tier = premium`.  

**Cite**: Trajectory R09, steps 1–5.
