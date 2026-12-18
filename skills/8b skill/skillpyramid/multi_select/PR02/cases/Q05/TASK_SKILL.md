# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying attribute-based check rules and submitting compliant reports with findings and decisions.

## Possible Strategies
1. Identify applicable checks based on attribute combinations
2. Inspect required checks to gather findings and evidence
3. Compile findings into a report with final decision

## Retrieved Lessons
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service == "true"` and `supplier_tier == "premium"` (both conditions met)
- **Check B (Account Ownership)**: Applicable when `supplier_tier == "premium"` (condition met)
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel == "direct"` (condition met)
- **Check A (Entity Identity)**: Always applicable

## Execution Checklist
1. **Inspect Check A** (`application_id: "P1", check_id: "A"`) - Verify entity identity consistency
2. **Inspect Check B** (`application_id: "P1", check_id: "B"`) - Validate account ownership match
3. **Inspect Check C** (`application_id: "P1", check_id: "C"`) - Confirm direct settlement document validity
4. **Inspect Check F** (`application_id: "P1", check_id: "F"`) - Verify onsite staff credentials
5. **Submit Report** with all applicable checks, findings, and decision

## Cautions
- Always inspect checks with unconditional applicability (Check A)
- Complete all checks even if defects are found
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.