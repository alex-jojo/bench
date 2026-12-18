# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by identifying applicable checks based on attributes, inspecting materials, documenting findings, and submitting a decision.

## Possible Strategies
1. Identify applicable checks using attribute combinations (settlement_channel, data_access, supplier_tier)
2. Execute mandatory checks (A and B) first
3. Inspect conditional checks (C and E) based on attribute values
4. Aggregate findings and submit report with decision

## Retrieved Lessons
- Always execute checks A and B for entity verification (multi-select-pr07-r19)
- Check C applies to direct settlement channels (multi-select-pr07-r13)
- Check E applies to anonymous data access (multi-select-pr07-r05)
- Conditional checks depend on at most two attributes (multi-select-pr07-r14)

## Execution Checklist
1. **Mandatory Checks** (always required):
   - Inspect A: Entity identity (applicant name vs credential)
   - Inspect B: Account ownership (entity ID match)
   
2. **Conditional Checks** (based on attributes):
   - Inspect C: Direct settlement documents (settlement_channel=direct)
   - Inspect E: Data processing terms (data_access=anonymous)

3. **Decision Making**:
   - If any check has defective findings → request_changes
   - If all checks are consistent → approve

## Cautions
- Attribute combinations may trigger different check requirements
- Check applicability based on policy rules, not check names
- Ensure all applicable checks are inspected before submission
- Verify findings from inspect calls before finalizing report

Current observations and environment feedback always override this skill.