# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using a fixed policy that maps checks to supplier attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Identify applicable checks based on the supplier's attributes
2. Execute inspections for each applicable check
3. Compile findings and evidence from inspections
4. Make approval decision based on consistency of findings

## Retrieved Lessons
- Attribute-based check applicability (multi-select-pr06-r04): Checks are functions of up to two attributes, not check names.
- Data access and settlement attributes (multi-select-pr06-r05): Direct settlement and anonymous data access require specific checks.
- Material handle referencing (multi-select-pr06-r16): Use material_handles from application for evidence IDs.
- Policy inference from attributes (multi-select-pr06-r18): Use supplier profile attributes to determine check applicability.

## Execution Checklist
1. Use supplier attributes to determine applicable checks:
   - Direct settlement_channel requires check C
   - Anonymous data_access requires check E
   - Check B applies when data_access is anonymous or personal
2. For each applicable check:
   a. Call inspect(application_id, check_id)
   b. Record finding and evidence_id from response
3. If any finding is inconsistent (e.g., "direct_settlement_material_invalid" or "data_terms_missing"):
   a. Use request_changes in final decision
4. Otherwise, use approve as final decision
5. Submit report with all applicable checks and their findings

## Cautions
- Never assume check applicability from check names alone
- Always use material_handles from application for evidence IDs
- Complete all applicable checks even if defects are found
- Reserve one call for final submission
- Do not exceed 12 tool calls

Current observations and environment feedback always override this skill.