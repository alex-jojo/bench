---
name: multi-select-pr02-r13
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Applicability Rules Inferred from Trajectory R13**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R13, `settlement_channel` was "platform," and inspection returned reward=1.  
   - **Unresolved**: No evidence for other `settlement_channel` values (e.g., "direct").  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R13, `data_access` was "personal," and inspection returned reward=1.  
   - **Unresolved**: No evidence for `data_access`="anonymous" or "none."  

3. **Check A (Entity identity)**  
   - **Applies**: Always required (no attribute dependency observed).  
   - **Observation**: Inspected and rewarded=1 in R13, but no attributes were explicitly tied to its applicability.  
   - **Unresolved**: No counterexamples; cannot confirm "always required" without additional data.  

4. **Check B (Account ownership)**  
   - **Applies**: Always required (no attribute dependency observed).  
   - **Observation**: Inspected and rewarded=1 in R13, but no attributes were explicitly tied to its applicability.  
   - **Unresolved**: Cannot confirm "always required" without additional data.  

5. **Check C (Direct settlement documents)**  
   - **Untested**: Not inspected in R13.  
   - **Hypothesis**: Likely applies when `settlement_channel` is **direct** (contrary to R13's "platform").  
   - **Unresolved**: No evidence for this or other conditions.  

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in R13.  
   - **Hypothesis**: Likely applies when `onsite_service` is **true** (contrary to R13's "false").  
   - **Unresolved**: No evidence for this or other conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - If `data_access` is **personal**, inspect **Check E**.  
   - Always inspect **Checks A and B** (tentatively).  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - If `onsite_service` is **true**, inspect **Check F**.  

2. **Submit report**:  
   - Include only checks with reward=1 (or confirmed applicability).  
   - Use findings and evidence IDs from inspections.  
   - If any check has a **defective finding**, submit `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: Cannot confirm "always required" without evidence of inapplicability.  
- **Checks C and F**: No observations to confirm or refute their conditions.  
- **Interactions between attributes**: No data to test combinations (e.g., `data_access` + `supplier_tier`).  

**Cite**: Trajectory R13, steps 1–5.
