# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting checks based on attribute-driven applicability rules and submit a decision (approve/request_changes) based on findings.

## Possible Strategies
1. Determine applicable checks using attribute-based rules from shared skill
2. Inspect required checks in the following order: A → C → F
3. Collect findings and evidence IDs from successful inspections
4. Submit report with all applicable checks and decision

## Retrieved Lessons
- Attribute-based check applicability rules from check-applicability-attribute-rules
- Inspection order and reporting logic from multi-select-pr04-r16
- Verification rules from multi-select-pr04-r20

## Execution Checklist
1. **Check A (Entity Identity)**: Always required. Use inspect("P1", "A") to verify applicant's name matches credential
2. **Check C (Direct settlement documents)**: Apply since settlement_channel is "direct". Use inspect("P1", "C") to verify document validity
3. **Check F (Onsite staff credentials)**: Apply since onsite_service is true. Use inspect("P1", "F") to verify staff credentials
4. After inspecting all applicable checks, submit report with findings and evidence IDs
5. Use request_changes if any finding is defective; otherwise approve

## Cautions
- Do not assume requirements based on check names; follow attribute-based rules
- Each check is independent and may require different attribute combinations
- Fixed review policy across all applications
- Reserve one call to submit final report

Current observations and environment feedback always override this skill.