# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes and submitting compliant reports with findings and evidence.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Execute inspect calls for required checks
3. Compile findings with evidence IDs
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- Use attribute-based check applicability rules from supplier-application-check-applicability-rules
- Always inspect Check A (Entity Identity) as it's always required
- Inspect Check C (Direct Settlement Documents) when settlement_channel is direct
- Inspect Check F (Onsite Staff Credentials) when onsite_service is true
- Reserve final call for submit_report

## Execution Checklist
1. Inspect Check A (Entity Identity) using inspect("P1","A")
2. Inspect Check C (Direct Settlement Documents) using inspect("P1","C")
3. Inspect Check F (Onsite Staff Credentials) using inspect("P1","F")
4. Compile findings from inspect results
5. Submit report with findings and evidence IDs using submit_report("P1",{checks:[{check_id:"A",finding:"consistent",evidence_id:"M1"},{check_id:"C",finding:"direct_settlement_material_invalid",evidence_id:"M3"},{check_id:"F",finding:"onsite_qualification_invalid",evidence_id:"M6"}],decision:"request_changes"})

## Cautions
- Ensure checks are evaluated based on exact attribute combinations
- Avoid including non-applicable checks
- Reserve final call for submission
- Verify findings match attribute conditions
- Handle defective material with request_changes

Current observations and environment feedback always override this skill.