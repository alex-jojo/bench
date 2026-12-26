# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by identifying applicable checks based on attribute combinations, inspecting required checks, and submitting a decision based on material consistency.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect each applicable check's material validity
3. Compile findings with evidence IDs
4. Submit report with decision (approve/request_changes)

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check A is always required
  - Check B required for premium tier
  - Check D required for platform settlement
  - Check E required for non-none data access
  - Check F required for onsite service
  - Check C only for direct settlement

## Execution Checklist
1. **Identify Attributes**: 
   - supplier_tier: premium
   - settlement_channel: platform
   - data_access: personal
   - onsite_service: true
   - settlement_region: domestic

2. **Select Applicable Checks**:
   - Check A (Entity Identity) - Always required
   - Check B (Account Ownership) - Premium tier
   - Check D (Platform Authorization) - Platform channel
   - Check E (Data Terms) - Personal data access
   - Check F (Onsite Credentials) - Onsite service

3. **Inspect Checks** (5 calls):
   - inspect(P1,A)
   - inspect(P1,B)
   - inspect(P1,D)
   - inspect(P1,E)
   - inspect(P1,F)

4. **Submit Report** (1 call):
   - submit_report(P1, {checks:[...], decision:approve/request_changes})

## Cautions
- Always inspect mandatory checks (A, E) first
- Handle defective findings by requesting changes but continue with other checks
- Reserve final call for submission
- Verify all applicable checks are inspected before submission
- Ensure evidence IDs match inspection results

Current observations and environment feedback always override this skill.