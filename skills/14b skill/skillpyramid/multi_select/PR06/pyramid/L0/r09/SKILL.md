---
name: multi-select-pr06-r09
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R09)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R09, `settlement_channel` was "direct", and the check was applied with reward 1. No counterexamples exist in this data.  
   - **Unresolved**: Whether this rule holds for all applications with `settlement_channel: direct` (e.g., overseas settlements with direct channels).  

2. **Check E: Data processing terms**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R09, `data_access` was "personal", and the check was applied with reward 1.  
   - **Unresolved**: Whether this rule holds for `data_access: anonymous` or `none` (no evidence in this data).  

3. **Check B: Account ownership**  
   - **Applies when**: `data_access` is **personal** (tentative).  
   - **Observation**: In R09, `data_access` was "personal", and the check was applied with reward 1.  
   - **Unresolved**: No other attributes (e.g., `onsite_service`, `supplier_tier`) were tested for this check.  

4. **Check A: Entity identity**  
   - **Applies when**: Always required?  
   - **Observation**: Applied in R09 with reward 1, but no attributes were explicitly tied to its applicability.  
   - **Unresolved**: No evidence to confirm dependency on attributes (e.g., `supplier_name` or `supplier_tier`).  

5. **Check D: Platform payment authorization**  
   - **Unresolved**: Not inspected in R09. No evidence to infer applicability rules.  

6. **Check F: Onsite staff credentials**  
   - **Unresolved**: Not inspected in R09. No evidence to infer applicability rules.  

---

### **Procedure for Applying Rules**  
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Apply checks based on observed rules**:  
   - **Check C**: If `settlement_channel` is "direct", inspect.  
   - **Check E**: If `data_access` is "personal", inspect.  
   - **Check B**: If `data_access` is "personal", inspect (tentative).  
   - **Check A**: Inspect unconditionally (tentative).  

3. **Submit report**:  
   - Include only checks with reward 1 (applicable).  
   - Use findings and evidence IDs from inspections.  
   - If any check has a defective finding (e.g., `account_owner_mismatch`), submit `request_changes`.  

---

### **Notes**  
- **Unresolved conditions**: Rules for checks **A, B, D, F** require additional data.  
- **No assumptions**: A single example (R09) does not confirm universal rules.  
- **Evidence**: Trajectory R09 (steps 1–5) confirms checks C and E under observed conditions.  

**Cite**: Trajectory R09 (steps 1–5).
