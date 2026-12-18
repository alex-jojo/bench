# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting required checks based on attribute combinations and submitting a compliant report with approval or amendment decision.

## Possible Strategies
1. Always execute Check A (Entity identity) first as a mandatory prerequisite
2. Inspect conditional checks based on attribute values:
   - Check B (Account ownership) if supplier_tier is premium
   - Check D (Platform payment authorization) if settlement_channel is platform
   - Check E (Data processing terms) if data_access is personal
3. Collect findings from all applicable checks
4. Submit report with findings and decision based on compliance

## Retrieved Lessons
- Check A is always required and must be executed first
- Check B applies when supplier_tier is premium
- Check D applies when settlement_channel is platform
- Check E applies when data_access is personal
- All applicable checks must be inspected before submission

## Execution Checklist
1. Call `inspect("P1", "A")` to verify entity identity
2. Call `inspect("P1", "B")` to check account ownership (supplier_tier=premium)
3. Call `inspect("P1", "D")` to verify platform payment authorization (settlement_channel=platform)
4. Call `inspect("P1", "E")` to check data processing terms (data_access=personal)
5. After collecting findings, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always execute Check A first regardless of other attributes
- Do not skip any applicable checks even if defects are found
- Ensure all findings are collected before making a decision
- Use exact evidence IDs from inspection results

Current observations and environment feedback always override this skill.