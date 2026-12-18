# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check applicability and submit findings based on inspection results.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect each required check in any order
3. Compile findings into a report with evidence IDs
4. Make approval or request_changes decision based on findings

## Retrieved Lessons
- Always inspect entity verification checks (A and B) first
- Platform payment settlements (settlement_channel: platform) require Check D
- Personal data access (data_access: personal) requires Check E
- Premium tier applications follow the same check rules as standard tiers

## Execution Checklist
1. Inspect Check A (Entity identity) using `inspect("P1", "A")`
2. Inspect Check B (Account ownership) using `inspect("P1", "B")`
3. Inspect Check D (Platform payment authorization) using `inspect("P1", "D")` (settlement_channel: platform)
4. Inspect Check E (Data processing terms) using `inspect("P1", "E")` (data_access: personal)
5. After inspecting all applicable checks, submit report with findings and evidence IDs

## Cautions
- Complete all applicable checks even if some findings are defective
- Verify that findings match material facts from inspection results
- Use `submit_report` only after inspecting all required checks
- The supplier tier (premium) does not affect check applicability in this case

Current observations and environment feedback always override this skill.