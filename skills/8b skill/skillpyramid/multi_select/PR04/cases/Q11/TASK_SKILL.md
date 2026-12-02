# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional checks to supplier applications based on attribute values and policy rules, starting with mandatory entity identity verification.

## Possible Strategies
1. Always inspect **Check A (Entity identity)** as a prerequisite
2. Inspect **Check C (Direct settlement documents)** when settlement_channel is "direct"
3. Inspect **Check D (Platform payment authorization)** when settlement_region is "overseas"
4. Inspect **Check E (Data processing terms)** when data_access is "anonymous"
5. Submit report with findings and evidence IDs from inspections

## Retrieved Lessons
- Check A is always required for entity verification
- Check C applies to direct settlements
- Check D applies to overseas settlements
- Check E applies to non-none data access
- Check B and F have conditional requirements not triggered in this case

## Execution Checklist
1. Call `inspect("P1", "A")` - Verify entity identity (always required)
2. Call `inspect("P1", "C")` - Check direct settlement documents (settlement_channel=direct)
3. Call `inspect("P1", "D")` - Check platform authorization (settlement_region=overseas)
4. Call `inspect("P1", "E")` - Check data processing terms (data_access=anonymous)
5. After all inspections, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always verify entity identity first
- Check D applicability depends on settlement_region
- Data access level determines Check E requirement
- Defective findings in any check require request_changes
- Ensure all applicable checks are inspected before submission

Current observations and environment feedback always override this skill.