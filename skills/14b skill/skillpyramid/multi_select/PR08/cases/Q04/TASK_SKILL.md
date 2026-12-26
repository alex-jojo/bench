# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using six predefined checks (A-F) and submit a report with findings and decision based on policy rules

## Possible Strategies
1. Use inspect tool to evaluate each check (A-F) for applicability based on supplier attributes
2. Collect findings and evidence IDs from successful inspections
3. Submit report with approve or request_changes decision based on findings

## Retrieved Lessons
- multi-select-pr08-r15: Focus on evaluating access, application, channel, data, direct, overseas, personal, region, report, review, settlement, standard, submit, supplier, tier attributes
- multi-select-pr08-r11: Emphasize policy-based review of supplier applications with specific attribute checks

## Execution Checklist
1. For each check (A-F), call inspect(application_id, check_id) to get material facts, finding, and evidence_id
2. Determine check applicability based on supplier profile attributes:
   - **Check A**: Required if `supplier_tier == "standard"` (observed in R15)
   - **Check B**: Required if `settlement_region == "overseas"` (observed in R15)
   - **Check C**: Required if `settlement_channel == "direct"` (confirmed in R11 and R14)
   - **Check D**: Required if `settlement_channel == "platform"` (observed in R09 and R17)
   - **Check E**: Required if `data_access == "personal"` (observed in R19)
   - **Check F**: Required if `onsite_service == true` (observed in R09 and R19)
3. Collect findings and evidence IDs from inspections
4. Submit report using submit_report with all applicable checks and decision:
   - **approve** if all applicable findings are consistent
   - **request_changes** if any applicable finding is defective

## Cautions
- Never assume check applicability based on check name
- Always follow policy rules for attribute-based evaluation
- Use only the inspect and submit_report functions from the action space

Current observations and environment feedback always override this skill.