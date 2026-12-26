---
name: multi-select-pr02-r11
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check Applicability Rules Derived from Observations**  
1. **Check B (Account ownership)**  
   - **Applicability Condition**: Requires `settlement_region == "overseas"` **and** `data_access == "none"`.  
   - **Evidence**: Trajectory R11, Step 1: Check B was applied (reward 1) for an application with `settlement_region: "overseas"` and `data_access: "none"`.  
   - **Untested Possibility**: Could depend on `supplier_tier` (e.g., only applies to "premium"), but no data confirms this.  

2. **Check C (Direct settlement documents)**  
   - **Applicability Condition**: Requires `settlement_channel == "direct"`.  
   - **Evidence**: Trajectory R11, Step 2: Check C was not applied (reward 0) for an application with `settlement_channel: "platform"`.  
   - **Ruled Out**: Does not apply when `settlement_channel` is "platform".  

3. **Check D (Platform payment authorization)**  
   - **Applicability Condition**: Requires `settlement_channel == "platform"`.  
   - **Evidence**: Trajectory R11, Step 3: Check D was applied (reward 1) for an application with `settlement_channel: "platform"`.  
   - **Untested Possibility**: Could depend on `settlement_region` (e.g., only applies to "overseas"), but no data confirms this.  

4. **Check E (Data processing terms)**  
   - **Applicability Condition**: Unknown.  
   - **Evidence**: No inspection performed in R11.  
   - **Unresolved**: Could depend on `data_access` or `supplier_tier`, but insufficient data.  

5. **Check F (Onsite staff credentials)**  
   - **Applicability Condition**: Unknown.  
   - **Evidence**: No inspection performed in R11.  
   - **Unresolved**: Could depend on `onsite_service` or `supplier_tier`, but insufficient data.  

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - For each check, evaluate the combination of up to two attributes from the application.  
   - Example: For Check B, verify if `settlement_region == "overseas"` and `data_access == "none"`.  
2. **Inspect Applicable Checks**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Collect findings and evidence IDs from valid inspections.  
3. **Submit Report**:  
   - Use `submit_report(application_id, report)` with all applicable checks, findings, and evidence IDs.  
   - Decide `approve` if all findings are valid; otherwise, `request_changes`.  

#### **Unresolved Cases**  
- **Check E and F**: No observations in R11 to infer rules.  
- **Check B**: Could depend on `supplier_tier`, but no data confirms this.  
- **Check D**: Could depend on `settlement_region`, but no data confirms this.  

#### **Citations**  
- **Check B**: Trajectory R11, Step 1 (reward 1).  
- **Check C**: Trajectory R11, Step 2 (reward 0).  
- **Check D**: Trajectory R11, Step 3 (reward 1).  

**Note**: This skill is provisional and requires further data to validate or refine rules for Checks E, F, and potential dependencies in Checks B and D.
