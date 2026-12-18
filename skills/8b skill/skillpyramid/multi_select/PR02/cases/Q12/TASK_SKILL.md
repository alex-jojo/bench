# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying attribute-based check rules, inspect applicable checks, and submit a decision based on material consistency.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Execute inspections for each applicable check
3. Compile findings with evidence IDs
4. Submit report with decision (approve/request_changes)

## Retrieved Lessons
- Attribute-based check conditions from check-applicability-rules
- Conditional check requirements from multi-select-pr02-r03
- Inspection workflow from supplier-application-review-policy

## Execution Checklist
1. **Determine Applicability**  
   - Check A (Entity Identity): Always applicable  
   - Check D (Platform Payment Authorization): settlement_channel is platform  
   - Other checks (B, C, E, F) are not applicable based on attributes  

2. **Inspect Checks**  
   - Call `inspect("P1", "A")` for Entity Identity  
   - Call `inspect("P1", "D")` for Platform Payment Authorization  

3. **Collect Findings**  
   - Verify findings for both checks:  
     - Check A: Must show consistent entity identity  
     - Check D: Must validate platform authorization  

4. **Submit Report**  
   - Include both applicable checks with findings and evidence IDs  
   - Decision:  
     - `approve` if both checks are consistent  
     - `request_changes` if any finding is defective  

## Cautions
- Always inspect checks with unconditional applicability (Check A)  
- Complete all checks even if defects are found  
- Ensure no duplicate checks in the report  
- Use correct evidence IDs from inspection results  

Current observations and environment feedback always override this skill.