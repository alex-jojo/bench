# Supplier Application Review Execution  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using attribute-based conditional checks (A-F) and submit a compliance report with findings and evidence.  

## Possible Strategies  
1. **Identify Applicable Checks**: Use public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine which checks (A-F) are required.  
2. **Conditional Inspection**: Execute `inspect(application_id, check_id)` for each applicable check.  
3. **Compile Findings**: Aggregate findings and evidence IDs from inspections.  
4. **Submit Report**: Use `submit_report` with findings and a decision (`approve` or `request_changes`) based on defect status.  

## Retrieved Lessons  
- **supplier-review-policy-framework**: Hierarchical conditional evaluation based on attributes.  
- **multi-select-pr03-r13**: Check B applies for `settlement_channel=platform`; Check E applies for `data_access≠none`.  
- **multi-select-pr03-r09**: Check B and D apply for `settlement_channel=platform`; Check F applies for `onsite_service=true`.  
- **multi-select-pr03-r03**: Check E applies for `data_access≠none`; Check F applies for `onsite_service=true`.  

## Execution Checklist  
1. **Check B (Account ownership)**:  
   - **Applicable**: `settlement_channel=platform` (current value: platform).  
   - **Action**: Call `inspect("P1", "B")`.  

2. **Check D (Platform payment authorization)**:  
   - **Applicable**: `settlement_channel=platform` (current value: platform).  
   - **Action**: Call `inspect("P1", "D")`.  

3. **Check E (Data processing terms)**:  
   - **Applicable**: `data_access=anonymous` (non-"none").  
   - **Action**: Call `inspect("P1", "E")`.  

4. **Check F (Onsite staff credentials)**:  
   - **Applicable**: `onsite_service=true`.  
   - **Action**: Call `inspect("P1", "F")`.  

5. **Compile Report**:  
   - Use findings from B, D, E, F.  
   - If all findings are "consistent", submit `approve`.  
   - If any finding is defective (e.g., "data_terms_missing"), submit `request_changes`.  

6. **Submit Report**:  
   - Call `submit_report("P1", {checks: [...], decision: "approve"/"request_changes"})`.  

## Cautions  
- **Check A (Entity identity)**: Not applicable for `supplier_tier=standard` (based on trajectory R13).  
- **Check C (Direct settlement documents)**: Not applicable for `settlement_channel=platform`.  
- **Unresolved Dependencies**: Check A/B may require additional validation if attributes change.  
- **Budget**: Ensure no more than 12 tool calls (4 inspect + 1 submit = 5 calls).  

Current observations and environment feedback always override this skill.