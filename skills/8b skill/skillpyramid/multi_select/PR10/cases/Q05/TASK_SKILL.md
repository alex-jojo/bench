# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a compliant report with approve/request_changes decision.

## Possible Strategies
1. Determine applicable checks using attribute relationships from historical observations
2. Execute inspections for applicable checks in any order
3. Compile findings and submit report with decision based on compliance

## Retrieved Lessons
- Use attribute-based check applicability rules from historical observations
- Always inspect all applicable checks even if defects are found
- Submit report only after inspecting all applicable checks

## Execution Checklist
1. **Identify Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check B (Account Ownership): Required due to premium tier and overseas region  
   - Check C (Direct Settlement Documents): Required due to direct settlement channel  
   - Check E (Data Processing Terms): Required due to premium tier  
   - Check F (Onsite Staff Credentials): Required due to onsite service  

2. **Inspect Applicable Checks**  
   - Call `inspect("P1", "A")` to verify entity identity  
   - Call `inspect("P1", "B")` to verify account ownership  
   - Call `inspect("P1", "C")` to validate direct settlement documents  
   - Call `inspect("P1", "E")` to check data processing terms  
   - Call `inspect("P1", "F")` to verify onsite staff credentials  

3. **Compile Findings**  
   - Collect `finding` and `evidence_id` from each successful inspection  
   - Use findings to determine compliance status  

4. **Submit Final Report**  
   - Call `submit_report("P1", {checks: [all applicable checks with findings], decision: "approve" or "request_changes"})`  
   - Reserve one call for submission  

## Cautions
- Ensure checks are evaluated based on correct attribute combinations
- Do not assume requirements based on check names
- Complete all applicable checks even if defects are found
- Verify findings from inspect calls before submitting report
- Monitor tool_call_budget (12 calls max)

Current observations and environment feedback always override this skill.