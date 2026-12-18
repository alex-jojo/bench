# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability and mandatory entity verification. Determines which checks to perform based on public attributes and submits findings with a decision.

## Possible Strategies
1. Always execute Check A (Entity identity) first as a mandatory prerequisite
2. Inspect conditional checks based on attribute values:
   - Check D (Platform payment authorization) when settlement_channel = platform
   - Check F (Onsite staff credentials) when onsite_service = true
3. Collect findings from all applicable checks
4. Submit report with findings and decision

## Retrieved Lessons
- Check A is always required (from multi-select-pr03-r17)
- Check D applies to platform settlements (from multi-select-pr03-r17)
- Check F applies to onsite services (from multi-select-pr03-r17)
- All checks must be completed regardless of defects (from multi-select-pr03-r19)

## Execution Checklist
1. Inspect Check A (Entity identity) using `inspect("P1", "A")`
2. Inspect Check D (Platform payment authorization) using `inspect("P1", "D")` (since settlement_channel = platform)
3. Inspect Check F (Onsite staff credentials) using `inspect("P1", "F")` (since onsite_service = true)
4. Collect findings and evidence IDs from all inspections
5. Submit report with all applicable checks and decision based on findings

## Cautions
- Check A must be executed first and cannot be skipped
- Conditional checks depend on exact attribute values (platform for D, true for F)
- Continue inspecting all checks even if defects are found
- Use `request_changes` if any applicable check has a defective finding

Current observations and environment feedback always override this skill.