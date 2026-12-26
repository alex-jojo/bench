# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review with attribute-based check applicability and report submission for applications with settlement_channel: direct, data_access: anonymous, settlement_region: domestic, and supplier_tier: premium.

## Possible Strategies
1. Inspect mandatory checks A (entity identity) and F (onsite staff credentials) first
2. Evaluate conditional checks based on attribute combinations:
   - Check B (Account ownership) always required
   - Check C (Direct settlement documents) required for direct channel
   - Check E (Data processing terms) not required for anonymous data access
   - Check D (Platform authorization) not required for domestic region and direct channel

## Retrieved Lessons
- Always inspect checks A and F as atomic components
- Check B is always required regardless of attributes
- Check C depends solely on settlement_channel being direct
- Check E depends solely on data_access being personal
- Check D depends on settlement_channel being platform or region being overseas

## Execution Checklist
1. Inspect check A (Entity identity) using `inspect("P1","A")`
2. Inspect check B (Account ownership) using `inspect("P1","B")`
3. Inspect check C (Direct settlement documents) using `inspect("P1","C")` (required for direct channel)
4. Inspect check F (Onsite staff credentials) using `inspect("P1","F")` (required for premium tier)
5. Collect findings from all applicable checks
6. Submit report with `submit_report("P1", {checks: [...], decision: "approve"})`

## Cautions
- Always inspect checks A and F even if other checks fail
- Verify check C applicability based on settlement_channel attribute
- Ensure all required checks are inspected before submission
- The final decision depends on defectiveness of any applicable findings

Current observations and environment feedback always override this skill.