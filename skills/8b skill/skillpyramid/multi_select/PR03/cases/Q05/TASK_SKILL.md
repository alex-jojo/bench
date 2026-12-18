# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications using attribute-based conditions and reusable components. Always execute Check A unconditionally.

## Possible Strategies
1. Always execute Check A (Entity Identity) first
2. Evaluate conditional checks based on attribute values:
   - Check B (Account ownership) if supplier_tier is premium
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check F (Onsite staff credentials) if onsite_service is true
   - Check E (Data processing terms) if data_access is not none
3. Inspect all applicable checks in any order
4. Submit report with findings and decision

## Retrieved Lessons
- Check A is always required as a mandatory prerequisite
- Check B applies when supplier_tier is premium
- Check C applies when settlement_channel is direct
- Check F applies when onsite_service is true
- Check E applies when data_access is not none
- Check D applies when settlement_channel is platform

## Execution Checklist
1. Call `inspect("P1", "A")` to verify entity identity
2. Call `inspect("P1", "B")` since supplier_tier is premium
3. Call `inspect("P1", "C")` since settlement_channel is direct
4. Call `inspect("P1", "F")` since onsite_service is true
5. Collect findings and evidence IDs from all applicable checks
6. Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always apply Check A unconditionally first
- Continue inspecting all checks even if defects are found
- Use exact evidence IDs from inspection results
- Budget limits apply to tool calls
- Policy may require checks based on tier or service type

Current observations and environment feedback always override this skill.