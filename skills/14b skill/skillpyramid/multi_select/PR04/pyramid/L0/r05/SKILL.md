---
name: multi-select-pr04-r05
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules Based on Observations (Trajectory R05)

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward=1) in this case.  
   - **Evidence**: No attributes explicitly linked to its applicability in this trajectory.  
   - **Conclusion**: **Uncertain**. Requires further data to determine if it is always required or conditional on specific attributes.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1) with `data_access=anonymous`.  
   - **Evidence**: No clear attribute dependency in this case.  
   - **Conclusion**: **Uncertain**. May be always required, but requires more examples to confirm.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not applied (reward=0) with `settlement_channel=platform`.  
   - **Evidence**: Likely **required only when `settlement_channel=direct`**.  
   - **Conclusion**: **Conditional** on `settlement_channel=direct`.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1) with `settlement_channel=platform`.  
   - **Evidence**: **Required when `settlement_channel=platform`**.  
   - **Conclusion**: **Conditional** on `settlement_channel=platform`.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward=1) with `data_access=anonymous`.  
   - **Evidence**: Likely **required when `data_access ≠ none`** (i.e., `anonymous` or `personal`).  
   - **Conclusion**: **Conditional** on `data_access` being `anonymous` or `personal`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not applied (reward=0) with `onsite_service=false`.  
   - **Evidence**: Likely **required only when `onsite_service=true`**.  
   - **Conclusion**: **Conditional** on `onsite_service=true`.  

---

#### Procedure for Applying Rules and Submitting the Report

1. **Evaluate Attributes**: For the current application, check the values of:  
   - `settlement_channel`  
   - `data_access`  
   - `onsite_service`  

2. **Apply Applicability Rules**:  
   - **Check C**: If `settlement_channel=direct`, inspect.  
   - **Check D**: If `settlement_channel=platform`, inspect.  
   - **Check E**: If `data_access=anonymous` or `personal`, inspect.  
   - **Check F**: If `onsite_service=true`, inspect.  
   - **Check A & B**: **Uncertain**; inspect if no further data is available to rule them out.  

3. **Inspect and Collect Findings**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Record `finding` and `evidence_id` from each inspection.  

4. **Submit Report**:  
   - Include only checks that were inspected and found applicable.  
   - If any finding is defective (e.g., `account_owner_mismatch`), set `decision=request_changes`.  
   - Use `submit_report(application_id, report)` with collected findings.  

---

#### Unresolved Cases  
- **Check A and B**: No clear attribute dependency in the provided trajectory. Further data is needed to confirm their conditions.  
- **Check E**: Confirmed for `data_access=anonymous`, but not tested for `data_access=personal`.  

**Cited Trajectory**: R05 (steps 1–6).  
**Note**: This skill is provisional and may require refinement with additional historical data.
