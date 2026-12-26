# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect materials, collect findings, and submit a decision based on results. The task class is Supplier Application Review.

## Possible Strategies
1. Determine applicable checks using attribute combinations:
   - Always inspect checks A and B
   - Inspect check C if settlement_region is domestic
   - Inspect check D if settlement_channel is platform
   - Inspect check E if data_access is personal
   - Inspect check F if onsite_service is true

2. Execute inspections in parallel where possible to optimize tool call budget

3. Submit findings with evidence IDs after completing all applicable checks

## Retrieved Lessons
- From multi-select-pr12-r14: Check C applies only to domestic settlements, Check D applies to platform payments, Check E applies to personal data access, Check F applies to onsite service
- From supplier-application-check-applicability-schema: Each check depends on at most two attributes
- From multi-select-pr12-r10: Check B applies to premium tier suppliers
- From multi-select-pr12-r13: Check A is always required

## Execution Checklist
1. **Check Applicability**:
   - Always inspect checks A and B (entity identity and account ownership)
   - Inspect check D (platform payment authorization) due to platform settlement channel
   - Inspect check E (data processing terms) due to personal data access
   - Inspect check F (onsite staff credentials) due to true onsite service

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` for entity identity verification
   - Call `inspect("P1", "B")` for account ownership validation
   - Call `inspect("P1", "D")` for platform payment authorization
   - Call `inspect("P1", "E")` for data processing terms
   - Call `inspect("P1", "F")` for onsite staff credentials

3. **Submit Report**:
   - After collecting findings, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Reserve one tool call for submission

## Cautions
- Always verify findings match exact enum values (consistent, mismatch, invalid, etc.)
- Defective material requires inspection but doesn't invalidate other checks
- Budget management: 12 tool calls available (including submission)
- Check B may require entity ID comparison for premium tier suppliers
- Ensure all applicable checks are inspected even if defects are found

Current observations and environment feedback always override this skill.