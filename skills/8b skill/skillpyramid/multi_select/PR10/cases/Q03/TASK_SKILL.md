# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks based on attribute combinations and submit findings with evidence IDs. The skill ensures all applicable checks are performed according to policy rules.

## Possible Strategies
1. Determine applicable checks using attribute relationships
2. Inspect required checks in any order
3. Collect findings and evidence IDs
4. Submit report with decision based on findings

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable (retrieved from multi-select-pr10-r03)
- **Check B (Account Ownership)**: Applicable when supplier_tier is premium (multi-select-pr10-r09)
- **Check D (Platform Payment Authorization)**: Applicable when settlement_channel is platform (multi-select-pr10-r09)
- **Check E (Data Processing Terms)**: Applicable when data_access is personal (multi-select-pr10-r19)
- **Check F (Onsite Staff Credentials)**: Applicable when onsite_service is true (multi-select-pr10-r07)

## Execution Checklist
1. **Check A**: Inspect entity identity using `inspect("P1", "A")`
2. **Check B**: Inspect account ownership using `inspect("P1", "B")`
3. **Check D**: Inspect platform payment authorization using `inspect("P1", "D")`
4. **Check E**: Inspect data processing terms using `inspect("P1", "E")`
5. **Check F**: Inspect onsite staff credentials using `inspect("P1", "F")`
6. **Submit Report**: After collecting findings, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Ensure checks are evaluated based on exactly two attributes as per policy
- Avoid redundant inspections of the same check
- Prioritize checks with higher policy relevance (e.g., Check D for platform settlements)
- Complete all applicable checks regardless of findings

Current observations and environment feedback always override this skill.