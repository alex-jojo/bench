---
name: multi-select-pr12-r09
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Trajectory R09**  
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: Inspected in step 1 with reward 1. The application’s `settlement_channel` is "platform", matching the condition.  
   - **Untested Possibility**: Could depend on additional attributes (e.g., `supplier_tier`), but no evidence rules this out in this case.  

2. **Check A (Entity Identity)**  
   - **Applicable when**: No explicit attribute dependency observed.  
   - **Evidence**: Inspected in step 2 with reward 1. The check passed regardless of attribute values.  
   - **Untested Possibility**: Might depend on `settlement_region` or `supplier_tier`, but this example does not confirm or refute this.  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Evidence**: Inspected in step 3 with reward 1. The application’s `data_access` is "anonymous", satisfying the condition.  
   - **Untested Possibility**: Could depend on `onsite_service` or `supplier_tier`, but this example does not confirm or refute this.  

4. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Evidence**: Inspected in step 4 with reward 1. The application’s `supplier_tier` is "premium", satisfying the condition.  
   - **Untested Possibility**: Could depend on `settlement_region` or `settlement_channel`, but this example does not confirm or refute this.  

#### **Uninspected Checks**  
- **Check C (Direct Settlement Documents)**:  
  - **Applicable when**: `settlement_channel == "direct"` (observed as "platform" in this case).  
  - **Evidence**: Not inspected. No rule established.  
- **Check F (Onsite Staff Credentials)**:  
  - **Applicable when**: `onsite_service == true` (observed as true in this case).  
  - **Evidence**: Not inspected. No rule established.  

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - For each check, evaluate its dependency on up to two attributes based on the rules above.  
   - Example: For check D, check if `settlement_channel == "platform"`.  
2. **Inspect Applicable Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  
3. **Submit Report**:  
   - Call `submit_report` with all applicable checks, findings, and evidence IDs.  
   - Decision: `approve` if all findings are consistent; `request_changes` if any findings are defective.  

#### **Unresolved Cases**  
- **Check A**: No attribute dependency observed, but could depend on other attributes (e.g., `settlement_region`).  
- **Check C and F**: Applicability rules not confirmed due to lack of inspection in this trajectory.  

#### **Citations**  
- **Trajectory R09, Step 1**: Check D applied due to `settlement_channel == "platform"`.  
- **Trajectory R09, Step 2**: Check A applied with no attribute dependency.  
- **Trajectory R09, Step 3**: Check E applied due to `data_access == "anonymous"`.  
- **Trajectory R09, Step 4**: Check B applied due to `supplier_tier == "premium"`.  

This skill is limited to the observed conditions in trajectory R09. Additional trajectories would refine or contradict these rules.
