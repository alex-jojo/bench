# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required checks, and submit findings with evidence IDs.

## Possible Strategies
1. Determine applicable checks using attribute rules
2. Inspect all applicable checks in any order
3. Compile findings and evidence IDs
4. Submit final report with decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability
- Always inspect checks that are applicable based on attribute values
- Submit report with findings and evidence IDs
- Use request_changes if any defective findings exist

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check D (Platform Payment Authorization): Required since settlement_channel is platform  
   - Check F (Onsite Staff Credentials): Required since onsite_service is true  

2. **Inspect Checks**  
   - Call `inspect("P1", "A")` to verify entity identity  
   - Call `inspect("P1", "D")` to check platform authorization  
   - Call `inspect("P1", "F")` to verify onsite credentials  

3. **Compile Findings**  
   - Collect findings and evidence IDs from inspect calls  
   - Verify if any findings are defective (e.g., inconsistent material)  

4. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Use `request_changes` if any defective findings exist  

## Cautions
- Ensure correct interpretation of attribute interactions  
- Handle defective materials properly  
- Maintain within tool call budget (12 calls max)  
- Do not inspect irrelevant checks to conserve budget  
- Complete all applicable checks even if defects are found  

Current observations and environment feedback always override this skill.