---
name: multi-select-pr08-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R14)**
1. **Check C (Direct settlement documents)**  
   - **Observation**: Reward `0` (inapplicable) when `settlement_channel` is **platform**.  
   - **Provisional Rule**: Check C applies **only when** `settlement_channel` is **direct**.  
   - **Unresolved**: No evidence for `settlement_channel = direct` (requires testing).

2. **Check D (Platform payment authorization)**  
   - **Observation**: Reward `1` (applicable) when `settlement_channel` is **platform**.  
   - **Provisional Rule**: Check D applies **if** `settlement_channel` is **platform**.  
   - **Unresolved**: No evidence for `settlement_channel = direct` (could also apply?).

3. **Check B (Account ownership)**  
   - **Observation**: Reward `1` (applicable) in this case.  
   - **Provisional Rule**: No clear attribute correlation. May depend on **supplier_tier = premium** (as in this case) or **data_access = personal** (untested).  
   - **Unresolved**: Requires testing with `supplier_tier = standard` or `data_access = none`.

4. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected (no reward).  
   - **Provisional Rule**: Applies **only when** `onsite_service` is **true** (not applicable here, as `onsite_service = false`).  
   - **Unresolved**: No evidence for `onsite_service = true`.

5. **Check E (Data processing terms)**  
   - **Observation**: Not inspected.  
   - **Provisional Rule**: May apply when `data_access` is **personal** (untested).  
   - **Unresolved**: No evidence for `data_access = none` or `anonymous`.

6. **Check A (Entity identity)**  
   - **Observation**: Not inspected.  
   - **Provisional Rule**: Unrelated to public attributes (no evidence).  
   - **Unresolved**: No data.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:
   - **Check C**: Only if `settlement_channel = direct`.  
   - **Check D**: Only if `settlement_channel = platform`.  
   - **Check F**: Only if `onsite_service = true`.  
   - **Check B/E**: Test with `supplier_tier = premium` or `data_access = personal` to confirm applicability.  

2. **Submit report**:
   - Include only checks with confirmed applicability (e.g., D in this case).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

---

#### **Key Notes**
- **Limitations**: Rules are provisional and based on a single trajectory (R14).  
- **Unresolved Cases**:  
  - Check B/E applicability depends on untested attributes.  
  - Check A and F require further inspection.  
- **Policy Compliance**: Always follow the fixed policy (no assumptions beyond observed conditions).  

**Cite**: Trajectory R14 (steps 1–4), reward annotations, and public attributes.
