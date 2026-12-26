---
name: multi-select-pr12-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A: Entity identity**  
   - **Observations**: Applied in this case (reward 1).  
   - **Rule**: Always required (no attributes explicitly determine applicability).  
   - **Unresolved**: No attributes are tied to this check; further data needed to confirm if it is universally required.

2. **Check B: Account ownership**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Likely required when **data_access** is **personal** (as in this case).  
   - **Unresolved**: Not tested for other **data_access** values (e.g., anonymous, none). May also depend on **supplier_tier**.

3. **Check C: Direct settlement documents**  
   - **Observations**: Not inspected.  
   - **Unresolved**: No evidence to determine conditions. Possibly required for **settlement_channel = direct**.

4. **Check D: Platform payment authorization**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Required when **settlement_channel = platform** (as in this case).  
   - **Evidence Rules Out**: Not required for **settlement_channel = direct**.

5. **Check E: Data processing terms**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Required when **data_access = personal** (as in this case).  
   - **Unresolved**: Not tested for **data_access = anonymous** or **none**.

6. **Check F: Onsite staff credentials**  
   - **Observations**: Not inspected.  
   - **Unresolved**: No evidence. Possibly required when **onsite_service = true**.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes**: For the current application, note **settlement_region**, **settlement_channel**, **data_access**, **onsite_service**, and **supplier_tier**.
2. **Select Checks**:  
   - Always apply **Check A**.  
   - Apply **Check D** if **settlement_channel = platform**.  
   - Apply **Check E** if **data_access = personal**.  
   - Apply **Check B** if **data_access = personal** (provisional).  
   - Skip **Check C** and **F** unless **settlement_channel = direct** or **onsite_service = true**, respectively.  
3. **Inspect and Report**: Use `inspect` for each applicable check. Submit a report with findings and evidence IDs. If any finding is defective (e.g., **Check A** mismatch), use `request_changes`.  

---

#### **Key Limitations**
- **Check B** and **Check E** may share conditions (e.g., **data_access = personal**), but this requires further testing.  
- **Check C** and **F** are untested in this trajectory; their rules remain unresolved.  
- A single example cannot confirm universal rules (e.g., **Check D** may have exceptions).  

**Cited Trajectory**: R10 (steps 1–5).  
**Evidence**: Check D applied for **settlement_channel = platform**; Check E applied for **data_access = personal**.
