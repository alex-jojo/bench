# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability and mandatory checks A and B.

## Possible Strategies
1. Inspect mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Evaluate conditional checks based on attributes:
   - Check D (Platform Payment Authorization) when settlement_channel is platform
   - Check E (Data Processing Terms) when data_access is personal
3. Submit report with all applicable checks

## Retrieved Lessons
- Always required checks A and B must be inspected regardless of other attributes
- Check D applies when settlement_channel is platform
- Check E applies when data_access is personal
- Onsite_service false means check F is not required

## Execution Checklist
1. Call `inspect("P1", "A")` - Entity identity verification
2. Call `inspect("P1", "B")` - Account ownership verification
3. Call `inspect("P1", "D")` - Platform payment authorization (settlement_channel is platform)
4. Call `inspect("P1", "E")` - Data processing terms (data_access is personal)
5. Collect findings and evidence IDs from successful inspections
6. Call `submit_report("P1", {checks: [...], decision: "approve"})`

## Cautions
- Always inspect mandatory checks A and B first
- Verify attribute conditions before inspecting conditional checks
- Defective findings in any check require request_changes decision
- Ensure all applicable checks are included in the report

Current observations and environment feedback always override this skill.