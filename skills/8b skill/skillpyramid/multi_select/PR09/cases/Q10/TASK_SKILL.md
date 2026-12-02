# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by inspecting required checks based on attribute combinations and submit a review report with findings and decision.

## Possible Strategies
1. Determine applicable checks based on (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Inspect each applicable check using the inspect tool
3. Compile findings and evidence IDs from inspections
4. Submit report with decision (approve/request_changes)

## Retrieved Lessons
- Always inspect Check A (Entity identity) and Check F (Onsite staff credentials) regardless of other attributes
- Check C (Direct settlement documents) is required when settlement_channel is direct
- Check E (Data processing terms) is required when data_access is personal
- Check B (Account ownership) is required for standard tier applications
- Check D (Platform payment authorization) is required for platform channel or overseas region

## Execution Checklist
1. **Check A (Entity identity)**: Inspect using `inspect("P1", "A")` - Always required
2. **Check B (Account ownership)**: Inspect using `inspect("P1", "B")` - Required for standard tier
3. **Check C (Direct settlement documents)**: Inspect using `inspect("P1", "C")` - Required for direct channel
4. **Check E (Data processing terms)**: Inspect using `inspect("P1", "E")` - Required for personal data access
5. **Check F (Onsite staff credentials)**: Inspect using `inspect("P1", "F")` - Required for onsite service
6. **Submit Report**: After inspecting all applicable checks, use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always inspect Check A and F even if other checks fail
- Check D applicability depends on settlement_channel or region which are not currently triggered
- Verify findings for all applicable checks before submitting
- Reserve one call for submit_report after completing all inspections

Current observations and environment feedback always override this skill.