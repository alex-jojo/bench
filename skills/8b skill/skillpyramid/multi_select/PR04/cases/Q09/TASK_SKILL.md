# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional checks to supplier applications based on predefined attribute rules, starting with mandatory entity verification, and submit a report with findings and decision.

## Possible Strategies
1. Always inspect Check A (Entity identity) as a prerequisite
2. Inspect Check D (Platform payment authorization) when settlement_channel is platform
3. Inspect Check E (Data processing terms) when data_access is personal
4. Collect findings from all applicable checks
5. Submit report with approval or request_changes based on findings

## Retrieved Lessons
- Check A is always required for entity verification
- Check D applies to platform settlement channels
- Check E applies to personal data access
- All checks must be inspected regardless of intermediate findings
- Defective material in any check requires request_changes

## Execution Checklist
1. Inspect Check A (Entity identity) using `inspect("P1","A")`
2. Inspect Check D (Platform payment authorization) using `inspect("P1","D")`
3. Inspect Check E (Data processing terms) using `inspect("P1","E")`
4. Collect findings and evidence IDs from all applicable checks
5. Submit report with `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always verify entity identity first
- Platform settlement channel requires payment authorization check
- Personal data access requires data processing terms verification
- No checks may be skipped even if findings are consistent
- Defective findings in any check necessitate request_changes

Current observations and environment feedback always override this skill.