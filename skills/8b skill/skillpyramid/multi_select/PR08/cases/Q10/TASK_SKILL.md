# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using attribute-based check applicability and policy rules to determine applicable checks, inspect required materials, and submit a decision.

## Possible Strategies
1. Determine applicable checks based on attribute combinations
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a structured report
4. Submit report with approval or change request decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability
- Delegate settlement-channel-specific checks (C/D) to shared skill
- Always inspect checks A (Entity Identity) and B (Account Ownership)
- Inspect check E (Data Processing Terms) when data_access is personal
- Inspect check F (Onsite Staff Credentials) when onsite_service is true
- Complete all applicable checks regardless of findings

## Execution Checklist
1. **Identify Attributes**: Extract `settlement_channel=direct`, `onsite_service=true`, `data_access=personal`, `supplier_tier=standard`
2. **Select Applicable Checks**:
   - **Check C** (Direct settlement documents) - settlement_channel is direct
   - **Check F** (Onsite staff credentials) - onsite_service is true
   - **Check E** (Data processing terms) - data_access is personal
   - **Check A** (Entity identity) - always required
   - **Check B** (Account ownership) - always required
3. **Inspect Materials**:
   - Call `inspect("P1", "C")` with material handle M3
   - Call `inspect("P1", "F")` with material handle M6
   - Call `inspect("P1", "E")` with material handle M5
   - Call `inspect("P1", "A")` with material handle M1
   - Call `inspect("P1", "B")` with material handle M2
4. **Submit Report**:
   - Collect findings and evidence IDs from inspections
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Ensure checks are applied based on exact attribute values
- Verify all required checks for the supplier tier (standard)
- Complete all applicable checks even if defects are found
- Reserve one call to finish with `submit_report`

Current observations and environment feedback always override this skill.