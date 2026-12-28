# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence IDs.

## Possible Strategies
1. Identify applicable checks using attribute combinations.
2. Inspect each applicable check.
3. Submit findings with evidence IDs and decision (approve/request_changes).

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (multi-select-pr02-r03).
- **Check B (Account Ownership)**: Required when supplier_tier is standard (multi-select-pr02-r03, multi-select-pr02-r15).
- **Check F (Onsite Staff Credentials)**: Required when onsite_service is true (multi-select-pr02-r03, multi-select-pr02-r15).
- **Check C, D, E**: Not required based on current attributes (data_access: none, settlement_channel: direct).

## Execution Checklist
1. **Check A**: Always apply. Inspect using `inspect("P1", "A")`.
2. **Check B**: Apply if supplier_tier is standard. Inspect using `inspect("P1", "B")`.
3. **Check F**: Apply if onsite_service is true. Inspect using `inspect("P1", "F")`.
4. Submit findings with evidence IDs and decision.

## Cautions
- Always verify findings even after defects.
- Unresolved checks (C, D, E) may require further evidence.
- Use `submit_report` only after completing all applicable checks.

Current observations and environment feedback always override this skill.