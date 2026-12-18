# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute dependencies and submitting findings using the inspect and submit_report tools.

## Possible Strategies
1. Perform mandatory entity verification checks (A and B) first
2. Inspect conditional checks based on attribute values:
   - Check D (Platform payment authorization) when settlement_channel is platform
   - Check F (Onsite staff credentials) when onsite_service is true
3. Aggregate findings from all applicable checks
4. Submit report with findings and decision

## Retrieved Lessons
- Always require entity verification checks (A and B) as per multi-select-pr09-r08
- Conditional checks depend on specific attribute combinations from supplier-check-applicability-rules
- Platform payment authorization (D) and onsite service checks (F) are required when conditions are met

## Execution Checklist
1. Inspect Check A (Entity identity) using `inspect("P1", "A")`
2. Inspect Check B (Account ownership) using `inspect("P1", "B")`
3. Inspect Check D (Platform payment authorization) using `inspect("P1", "D")` (settlement_channel is platform)
4. Inspect Check F (Onsite staff credentials) using `inspect("P1", "F")` (onsite_service is true)
5. Collect findings and evidence IDs from all inspections
6. Submit report with all applicable checks and decision based on findings

## Cautions
- Entity checks (A and B) are always required regardless of other attributes
- Conditional checks must only be performed when their attribute conditions are met
- Complete all applicable checks even if defects are found
- Use `request_changes` if any findings are defective, otherwise approve

Current observations and environment feedback always override this skill.