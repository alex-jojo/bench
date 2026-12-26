---
name: multi-select-pr05-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory (ID: `R11`), the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: No clear dependency on public attributes (supplier_name is not a public attribute).  
   - **Unresolved**: Cannot determine conditions. Requires further data to confirm if always required or tied to another attribute.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `data_access = "personal"` (correlated with this check).  
   - **Rule**: Required when `data_access = "personal"`.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: First inspection rewarded `0` (inapplicable).  
   - **Attributes**: `settlement_channel = "platform"` (check not required here).  
   - **Rule**: Required only when `settlement_channel = "direct"`.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `settlement_channel = "platform"` (correlated with this check).  
   - **Rule**: Required when `settlement_channel = "platform"`.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `data_access = "personal"` (correlated with this check).  
   - **Rule**: Required when `data_access = "personal"`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `onsite_service = true` (correlated with this check).  
   - **Rule**: Required when `onsite_service = true`.  

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above:  
   - **If** `settlement_channel = "platform"` → Include **Check D**.  
   - **If** `settlement_channel = "direct"` → Include **Check C**.  
   - **If** `data_access = "personal"` → Include **Checks B** and **E**.  
   - **If** `onsite_service = true` → Include **Check F**.  
   - **Check A** is unresolved; include if no further data contradicts its always-required status.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs. If any check returns a defective finding (e.g., `account_owner_mismatch`), set the decision to `request_changes`.  

---

#### **Unresolved Cases**
- **Check A**: No public attribute dependency is confirmed. Requires additional trajectories to determine if it is always required or tied to an unobserved condition (e.g., `supplier_tier`).  
- **Check B and E**: Both depend on `data_access = "personal"`. No evidence rules out other scenarios (e.g., `data_access = "anonymous"`).  

---

#### **Example Application**
For an application with:  
- `settlement_channel = "platform"`,  
- `data_access = "personal"`,  
- `onsite_service = true`,  

**Applicable checks**: A, B, D, E, F.  
**Inapplicable check**: C (due to `settlement_channel ≠ "direct"`).  

**Report**: Include findings for all applicable checks. If any finding is defective (e.g., `account_owner_mismatch`), set decision to `request_changes`.  

--- 

**Citations**:  
- Trajectory `R11`, steps 1–7.  
- Reward annotations for checks B, C, D, E, F.
