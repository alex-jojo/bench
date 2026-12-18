# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes and submitting findings with a decision.

## Possible Strategies
1. Use attribute-based rules to identify required checks
2. Inspect all applicable checks to gather findings
3. Submit a report with findings and decision

## Retrieved Lessons
- Checks depend on combinations of at most two attributes
- Always inspect checks explicitly required by policy
- Use material_handles from the application profile

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check D (Platform Payment Authorization): Required when settlement_channel is platform  

2. **Inspect Required Checks**  
   - Call `inspect("P1", "A")` to verify entity identity  
   - Call `inspect("P1", "D")` to verify platform authorization  

3. **Submit Report**  
   - After inspections, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  

## Cautions
- Policy may require checks even with missing attributes
- Ensure all applicable checks are inspected before submission
- Use only the current application_id ("P1") and material_handles from the profile

Current observations and environment feedback always override this skill.