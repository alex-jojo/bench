# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based compliance verification for supplier applications, determining applicable checks and submitting review decisions based on material consistency

## Possible Strategies
1. Determine applicable checks using attribute interactions
2. Inspect all applicable checks for material consistency
3. Compile findings with evidence IDs
4. Submit final decision based on inspection results

## Retrieved Lessons
- Use attribute-based check applicability determination for check selection
- Inspect all applicable checks regardless of initial findings
- Submit report with complete findings and proper decision logic

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check C (Direct settlement documents): settlement_channel is direct
   - Check E (Data processing terms): data_access is personal

2. **Inspect Required Checks**:
   - Call `inspect("P1", "C")` to verify direct settlement documents
   - Call `inspect("P1", "E")` to check data processing terms

3. **Analyze Inspection Results**:
   - If any check has a defective finding (e.g., "direct_settlement_material_invalid" or "data_terms_missing"), use request_changes
   - If all checks are consistent, submit approve decision

4. **Submit Final Report**:
   - Include all applicable checks with findings and evidence IDs
   - Decision: approve if all checks pass, request_changes if any defects found

## Cautions
- Attribute interactions may require checking up to two attributes per check
- Ensure all applicable checks are inspected even if some findings are defective
- Policy may require checks even if attributes seem to meet requirements
- Defective materials require inspection but do not automatically invalidate the application

Current observations and environment feedback always override this skill.