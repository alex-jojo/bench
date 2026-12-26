# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting each check, and submitting findings with a decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect each applicable check to gather findings and evidence
3. Submit a report with findings and decision based on inspection results

## Retrieved Lessons
- **Check Applicability**: 
  - Check A (Entity identity) is always required
  - Check B (Account ownership) is required for standard tier applications
  - Check D (Platform payment authorization) applies when settlement_channel is platform
  - Check E (Data processing terms) applies when data_access is not none
  - Check F (Onsite staff credentials) applies when onsite_service is true

## Execution Checklist
1. **Inspect Check A** (Entity identity) using `inspect("P1", "A")`  
   - Verify applicant's name matches credential  
   - Evidence ID: M1  

2. **Inspect Check B** (Account ownership) using `inspect("P1", "B")`  
   - Compare account owner's entity ID with applicant's  
   - Evidence ID: M2  

3. **Inspect Check D** (Platform payment authorization) using `inspect("P1", "D")`  
   - Verify authorizing entity and signature record  
   - Evidence ID: M4  

4. **Inspect Check E** (Data processing terms) using `inspect("P1", "E")`  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Evidence ID: M5  

5. **Inspect Check F** (Onsite staff credentials) using `inspect("P1", "F")`  
   - Validate staff member's employer and credential  
   - Evidence ID: M6  

6. **Submit Report** using `submit_report("P1", {checks, decision})`  
   - Include findings from all applicable checks  
   - Decision: `approve` if all findings are consistent, `request_changes` otherwise  

## Cautions
- Ensure all applicable checks are inspected even if defects are found
- Reserve one tool call for `submit_report`
- Verify findings match inspection results and attribute values
- Check D applies for platform settlements (current case)
- Check E applies for anonymous data access (current case)
- Check F applies for onsite service (current case)

Current observations and environment feedback always override this skill.