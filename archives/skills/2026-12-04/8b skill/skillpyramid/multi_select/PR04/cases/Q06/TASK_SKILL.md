# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting materials, and submitting findings according to policy rules.

## Possible Strategies
1. Inspect mandatory checks first (Check A: Entity identity)
2. Apply conditional checks based on attributes:
   - Check D (Platform payment authorization) if settlement_channel is platform
   - Check B (Account ownership) if supplier_tier is standard
3. Compile findings and submit report

## Retrieved Lessons
- Always inspect Check A for entity verification
- Check D applies when settlement_channel is platform
- Check B applies when supplier_tier is standard
- Defective findings require request_changes

## Execution Checklist
1. Inspect Check A (Entity identity) using application_id P1
   - Verify applicant's name matches credential
   - Expected finding: consistent
   - Evidence ID: M1

2. Inspect Check D (Platform payment authorization) using application_id P1
   - Check authorizing entity and signature verification
   - Expected finding: consistent
   - Evidence ID: M4

3. Inspect Check B (Account ownership) using application_id P1
   - Compare applicant_entity_id with account_owner_entity_id
   - Expected finding: consistent
   - Evidence ID: M2

4. Submit report with findings and evidence IDs
   - Decision: approve if all checks are consistent, request_changes otherwise

## Cautions
- Always prioritize entity verification (Check A)
- Conditional checks depend on specific attribute values
- Defective material in any check requires request_changes
- Ensure all applicable checks are inspected before submission

Current observations and environment feedback always override this skill.