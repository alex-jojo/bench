# Supplier Application Review Policy (PR01_multi_v1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications against a fixed policy using attribute-based checks for settlement, data access, and service requirements.

## Possible Strategies
1. Map each check (A-F) to its required attributes using policy rules
2. Execute inspections for applicable checks based on current application attributes
3. Compile findings and evidence IDs from inspections
4. Decide approval based on consistency of all applicable checks

## Retrieved Lessons
- Check applicability depends on specific attribute combinations (from multi-select-pr08-r11)
- Must inspect all applicable checks even if defects are found (from multi-select-pr08-r15)
- Decision requires evaluating all findings before submission (from multi-select-pr08-r17)

## Execution Checklist
1. Identify applicable checks based on:
   - A (Entity identity) when supplier_tier=standard
   - C (Direct settlement documents) when settlement_channel=direct
   - E (Data processing terms) when data_access=personal
   - F (Onsite staff credentials) when onsite_service=true
2. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from response
3. After all inspections:
   - If any finding is inconsistent, use request_changes
   - Otherwise, use approve
4. Submit report with all applicable checks and their findings

## Cautions
- Do not assume check requirements based on check names
- Always use actual attribute values from application profile
- Complete all inspections before making final decision
- Budget allows 12 calls (including submission)

Current observations and environment feedback always override this skill.