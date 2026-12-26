---
name: multi-select-pr04-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R12)**

1. **Check A (Entity identity)**  
   - **Observations**: Applicable in R12 (reward 1). Supplier name matched credential name.  
   - **Unresolved**: No attributes directly tied to applicability. May be required for all applications, but this cannot be confirmed with one example.  
   - **Untested Possibility**: Always required.  
   - **Evidence Rules Out**: No attributes (e.g., `data_access`, `supplier_tier`) were explicitly linked to this check’s applicability in this case.

2. **Check B (Account ownership)**  
   - **Observations**: Applicable in R12 (reward 1). Applicant and account owner entity IDs matched.  
   - **Unresolved**: No attributes explicitly tied to this check’s applicability. Supplier_tier was "premium" here, but this may be coincidental.  
   - **Untested Possibility**: Required when `supplier_tier` is "premium."  
   - **Evidence Rules Out**: No direct link to attributes like `settlement_region` or `data_access` in this case.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applicable in R12 (reward 1). `settlement_channel` was "direct."  
   - **Provisional Rule**: Required when `settlement_channel` is "direct."  
   - **Untested Possibility**: May also apply to other channels (e.g., "platform") if material defects exist.  
   - **Evidence Rules Out**: Not required when `settlement_channel` is "platform."

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected in R12.  
   - **Unresolved**: No data to infer applicability. Could depend on `settlement_channel` being "platform" or other attributes.  
   - **Untested Possibility**: Required when `settlement_channel` is "platform."  
   - **Evidence Rules Out**: No evidence to confirm or deny in this case.

5. **Check E (Data processing terms)**  
   - **Observations**: Applicable in R12 (reward 1). `data_access` was "personal."  
   - **Provisional Rule**: Required when `data_access` is "personal."  
   - **Untested Possibility**: May also apply to "anonymous" or "none" if material defects exist.  
   - **Evidence Rules Out**: Not required when `data_access` is "none" or "anonymous."

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Applicable in R12 (reward 1). `onsite_service` was `true`.  
   - **Provisional Rule**: Required when `onsite_service` is `true`.  
   - **Untested Possibility**: May also apply when `onsite_service` is `false` if material defects exist.  
   - **Evidence Rules Out**: Not required when `onsite_service` is `false`.

---

### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**  
   - **C**: If `settlement_channel` is "direct", inspect.  
   - **E**: If `data_access` is "personal", inspect.  
   - **F**: If `onsite_service` is `true`, inspect.  
   - **A, B, D**: Inspect unconditionally (based on R12) but note unresolved dependencies.  

2. **Report Findings**  
   - Include only checks with rewarded inspections (e.g., A, B, C, E, F in R12).  
   - Use findings and evidence IDs from inspections (e.g., `evidence_id: V1` for E).  
   - If any finding is defective (e.g., F’s `onsite_qualification_invalid`), submit `request_changes`.  

3. **Submit Report**  
   - Use `submit_report` with all applicable checks and their findings.  

---

### **Unresolved Cases**  
- **Check A and B**: No clear attribute dependency. Requires more data to confirm.  
- **Check D**: Not observed in R12; applicability unknown.  

This skill is provisional and must be validated with additional trajectories.
