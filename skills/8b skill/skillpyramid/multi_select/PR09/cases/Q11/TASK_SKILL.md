# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using standardized checks based on attribute dependencies and submit a compliant report.

## Possible Strategies
1. Inspect entity identity (A) and account ownership (B) checks always required
2. Inspect direct settlement documents (C) when settlement_channel is direct
3. Inspect data processing terms (E) when data_access is not "none"
4. Submit report with findings and decision

## Retrieved Lessons
- Always require entity verification checks (A/B) through the shared skill
- Direct settlement documents (C) apply when settlement_channel is direct
- Data processing terms (E) apply when data_access is not "none"
- Onsite service (F) applies when onsite_service is true
- Platform payment authorization (D) applies when settlement_channel is platform

## Execution Checklist
1. Call `inspect("P1", "A")` to verify entity identity
2. Call `inspect("P1", "B")` to verify account ownership
3. Call `inspect("P1", "C")` for direct settlement documents
4. Call `inspect("P1", "E")` for data processing terms
5. After inspections, call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Entity verification checks (A/B) are always required regardless of other attributes
- Data processing terms (E) apply when data_access is not "none" (includes anonymous)
- Ensure all applicable checks are inspected before submission
- Use findings from inspections to determine approval or changes
Current observations and environment feedback always override this skill.