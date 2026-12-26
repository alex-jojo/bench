# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review and report submission based on predefined checks and attributes.  

## Possible Strategies  
1. Identify checks applicable based on the supplier profile attributes.  
2. Use the `inspect` tool for each applicable check to gather findings and evidence.  
3. Compile results and submit a report using `submit_report`, deciding to approve or request changes.  

## Retrieved Lessons  
- **multi-select-pr03-r03**: Check C does not apply when `settlement_region == "domestic"` and `settlement_channel == "direct"`.  
- **multi-select-pr03-r14**: Check F applies when `onsite_service == true`.  
- **multi-select-pr03-r19**: Check E applies when `data_access == "personal"`.  
- **multi-select-pr03-r17**: Check A applies when `onsite_service == true`.  
- **multi-select-pr03-r18**: Check B is always inspected (provisional).  

## Execution Checklist  
1. **Check A (Entity Identity)**:  
   - **Applies**: `onsite_service == true` (current profile: true).  
   - **Action**: Call `inspect("P1", "A")`.  

2. **Check B (Account Ownership)**:  
   - **Applies**: Always inspected (provisional rule).  
   - **Action**: Call `inspect("P1", "B")`.  

3. **Check C (Direct Settlement Documents)**:  
   - **Applies**: Only if `settlement_region != "domestic"` or `settlement_channel != "direct"` (current profile: domestic + direct → **inapplicable**).  
   - **Action**: Skip.  

4. **Check D (Platform Payment Authorization)**:  
   - **Applies**: Only if `settlement_channel == "platform"` (current profile: direct → **inapplicable**).  
   - **Action**: Skip.  

5. **Check E (Data Processing Terms)**:  
   - **Applies**: `data_access == "personal"` (current profile: true).  
   - **Action**: Call `inspect("P1", "E")`.  

6. **Check F (Onsite Staff Credentials)**:  
   - **Applies**: `onsite_service == true` (current profile: true).  
   - **Action**: Call `inspect("P1", "F")`.  

7. **Submit Report**:  
   - Collect findings from applicable checks (A, B, E, F).  
   - If any finding is defective (e.g., `onsite_qualification_invalid`), use `request_changes`.  
   - Otherwise, use `approve`.  
   - **Action**: Call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.  

## Cautions  
- **Check A and B**: Provisional rules may require further validation.  
- **Check C and D**: Explicitly inapplicable based on current profile.  
- **Check E and F**: Ensure validity of findings (e.g., data terms present, staff credentials valid).  
- **Defective Material**: Inspecting defective material still earns reward points but requires `request_changes`.  

Current observations and environment feedback always override this skill.