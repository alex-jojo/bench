---
name: multi-select-pr08-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R15)**
1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier` is **standard**.  
   - **Observation**: In R15, `supplier_tier` was "standard," and the check was marked applicable (reward = 1).  
   - **Unresolved**: No data on whether this rule holds for `premium` tier.

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_region` is **overseas**.  
   - **Observation**: In R15, `settlement_region` was "overseas," and the check was applicable (reward = 1).  
   - **Unresolved**: No data on whether this rule holds for `domestic` settlements.

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R15, `settlement_channel` was "platform," and the check was applicable (reward = 1).  
   - **Unresolved**: No data on whether this rule holds for `direct` settlements.

4. **Check E (Data processing terms)**  
   - **Does not apply when**: `data_access` is **none**.  
   - **Observation**: In R15, `data_access` was "none," and the check was inapplicable (reward = 0).  
   - **Unresolved**: No data on whether this rule holds for `anonymous` or `personal` data access.

5. **Check C (Direct settlement documents)**  
   - **No evidence**: Not inspected in R15.  
   - **Unresolved**: No conditions inferred.

6. **Check F (Onsite staff credentials)**  
   - **No evidence**: Not inspected in R15.  
   - **Unresolved**: No conditions inferred.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - For `settlement_channel = platform`, inspect **D**.  
   - For `data_access = none`, skip **E**.  
   - For `supplier_tier = standard`, inspect **A**.  
   - For `settlement_region = overseas`, inspect **B**.  

2. **Report only applicable checks**:  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Handle unresolved conditions**:  
   - If attributes fall outside observed cases (e.g., `data_access = personal`), inspect **E** as a precaution.  
   - For untested checks (C, F), inspect only if attributes align with inferred dependencies (e.g., `onsite_service = true` for **F**).

---

#### **Key Notes**
- **Reward = 0** for **E** in R15 confirms it is **not required** when `data_access = none`.  
- **Reward = 1** for **A**, **B**, and **D** in R15 supports their conditional applicability.  
- **No evidence** exists for checks **C** and **F** in this trajectory.  
- **Avoid assumptions**: A single example does not confirm universal rules. Re-evaluate with additional data.  

--- 

**Citations**:  
- Trajectory R15, steps 1–5 (checks A, B, D, E inspected; reward values and attributes recorded).
