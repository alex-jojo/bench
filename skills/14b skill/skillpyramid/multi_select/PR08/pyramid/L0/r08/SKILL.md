---
name: multi-select-pr08-r08
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Applicability Rules (Established from Trajectory R08)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Reward = 1 in R08 (settlement_channel = direct).  
   - **Evidence**: `settlement_channel` directly triggers this check.  

2. **Check D (Platform payment authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: Reward = 0 in R08 (settlement_channel = direct).  
   - **Evidence**: This check is likely required only when `settlement_channel` is **platform** (untested in this case).  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Reward = 1 in R08 (data_access = personal).  
   - **Evidence**: The presence of personal data access necessitates verification of terms.  

4. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Reward = 1 in R08 (data_access = personal).  
   - **Evidence**: Personal data access likely requires account ownership verification.  

5. **Check A (Entity identity)**  
   - **Applies when**: Supplier name matches credential name (independent of attributes).  
   - **Observation**: Reward = 1 in R08 (names matched).  
   - **Unresolved**: No attribute dependency confirmed; may be always required.  

6. **Check F (Onsite staff credentials)**  
   - **Unresolved**:  
     - **Tested condition**: `onsite_service` = true, `supplier_tier` = standard, `data_access` = personal.  
     - **Observation**: Reward = 0 (check was applied but deemed inapplicable).  
     - **Possibility 1**: May apply only when `onsite_service` = true **and** `supplier_tier` = premium (untested).  
     - **Possibility 2**: May not apply when `data_access` = personal (contradicts intuition; requires further data).  

---

#### **Procedure for Applying Rules**

1. **Identify Application Attributes**:  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

2. **Select Applicable Checks**:  
   - **Always apply**: Check A (entity identity), Check C (direct settlement), Check E (personal data).  
   - **Conditional checks**:  
     - Check B (account ownership) if `data_access` = personal.  
     - Check D (platform authorization) if `settlement_channel` = platform.  
     - Check F (onsite staff) if `onsite_service` = true **and** `supplier_tier` = premium (unconfirmed).  

3. **Submit Report**:  
   - Include only checks with confirmed applicability (e.g., Check C, E, A in R08).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**:  
     - `approve` if all applicable checks are "consistent".  
     - `request_changes` if any applicable check is "defective".  

---

#### **Unresolved Cases**  
- **Check F**: No clear attribute dependency; requires additional data to confirm conditions.  
- **Check A**: No attribute dependency inferred; may be always required or tied to `data_access` (unconfirmed).  

#### **Citations**  
- Trajectory R08, steps 1–6: Rewards and findings for checks A–F.  
- Policy constraints: Each check depends on ≤2 attributes (no ID or material quality dependencies).
