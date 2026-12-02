# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting materials, compiling findings, and submitting a report with approval or change request decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs from inspections
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- Always inspect checks A and B regardless of attributes
- Inspect check C when settlement_channel is direct
- Skip checks D, E, F based on attribute values
- Complete all applicable checks before submission
- Use findings to determine approval status

## Execution Checklist
1. **Check Applicability**  
   - Check A (Entity identity): Always required  
   - Check B (Account ownership): Always required  
   - Check C (Direct settlement documents): Required (settlement_channel is direct)  
   - Check D (Platform authorization): Skipped (channel is direct)  
   - Check E (Data terms): Skipped (data_access is anonymous)  
   - Check F (Onsite credentials): Skipped (onsite_service is false)  

2. **Inspect Materials**  
   - Call `inspect("P1", "A")` for entity identity verification  
   - Call `inspect("P1", "B")` for account ownership check  
   - Call `inspect("P1", "C")` for direct settlement documents  

3. **Compile Findings**  
   - Collect `finding` and `evidence_id` from successful inspections  
   - Verify consistency of all findings  

4. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include only applicable checks with their findings and evidence IDs  

## Cautions
- Complete all applicable checks even if defects are found  
- Do not include checks D, E, or F when their conditions are not met  
- Use `request_changes` if any findings are inconsistent  
- Reserve one call for submission (12th call may submit)  

Current observations and environment feedback always override this skill.