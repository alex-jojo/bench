# Supplier Review Check Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting applicable checks (A–F) based on public attributes and submit findings for approval or request changes.

## Possible Strategies
1. Identify applicable checks using attribute-based rules
2. Inspect each applicable check in any order
3. Collect findings and evidence IDs
4. Submit report with decision based on findings

## Retrieved Lessons
- Always apply checks A and B regardless of attributes
- Check C applies when settlement_channel is direct
- Check F applies when onsite_service is true
- Check E is excluded when data_access is "none"
- Check D is excluded when settlement_channel is direct

## Execution Checklist
1. Identify applicable checks:
   - Check A (Entity identity)
   - Check B (Account ownership)
   - Check C (Direct settlement documents)
   - Check F (Onsite staff credentials)

2. Inspect each applicable check:
   - Call `inspect(application_id, check_id)` for each check
   - Record findings and evidence IDs

3. Submit report:
   - Include all applicable checks with findings
   - Decide "approve" if all checks are consistent, otherwise "request_changes"

## Cautions
- Always inspect all applicable checks even after finding defects
- Use exact attribute values (e.g., "none" for data_access)
- Check C and D are mutually exclusive based on settlement_channel
- Check E requires data_access ≠ "none"
- Policy requires completing all applicable checks

Current observations and environment feedback always override this skill.