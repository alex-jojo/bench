# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating check applicability based on attribute combinations, inspecting required checks, and submitting a decision based on compliance status.

## Possible Strategies
1. Inspect mandatory checks first (Check A: Entity identity)
2. Apply conditional checks based on supplier attributes:
   - Check B (Account ownership) if supplier_tier is premium
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check E (Data processing terms) if data_access is anonymous
3. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always inspect Check A for entity verification (multi-select-pr04-r07)
- Check B applies to premium tier suppliers (multi-select-pr04-r02)
- Check C applies to direct settlement channels (multi-select-pr04-r12)
- Check E applies to anonymous data access (multi-select-pr04-r07)

## Execution Checklist
1. Inspect Check A (Entity identity) using `inspect("P1", "A")`
2. Inspect Check B (Account ownership) using `inspect("P1", "B")` (required for premium tier)
3. Inspect Check C (Direct settlement documents) using `inspect("P1", "C")` (required for direct channel)
4. Inspect Check E (Data processing terms) using `inspect("P1", "E")` (required for anonymous access)
5. Collect findings and evidence IDs from all applicable checks
6. Submit report with `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always inspect Check A first as it's mandatory
- Verify attribute conditions before inspecting conditional checks
- Reserve one call for submit_report (budget limit: 12 calls)
- Defective findings require request_changes but all checks must be completed

Current observations and environment feedback always override this skill.