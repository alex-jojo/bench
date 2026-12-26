# Supplier Application Review Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting a decision with findings and evidence.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect each applicable check to gather findings and evidence
3. Compile findings into a report
4. Submit report with approval or request changes decision

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check D (Platform Payment Authorization) applies when settlement_channel is platform
- Check C, E, F are inapplicable based on current profile
- Check B may depend on supplier_tier (unresolved)
- Check E may depend on data_access (unresolved)

## Execution Checklist
1. Inspect Check A (Entity Identity) using `inspect("P1", "A")`  
   - Verify applicant name matches credential  
   - Expected finding: consistent  

2. Inspect Check D (Platform Payment Authorization) using `inspect("P1", "D")`  
   - Verify authorizing entity and signature  
   - Expected finding: consistent  

3. After inspecting all applicable checks:  
   - Call `submit_report("P1", {checks: [...], decision: "approve"})`  
   - Include findings and evidence IDs from inspections  
   - Use "request_changes" if any findings are defective  

## Cautions
- Some checks may not apply based on attribute values
- Ensure all applicable checks are inspected before submission
- Material defects require request_changes decision
- Do not inspect checks that are explicitly inapplicable based on profile

Current observations and environment feedback always override this skill.