# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for a supplier application based on attribute combinations, inspect required checks, compile findings, and submit a decision based on material consistency.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect each applicable check to gather findings and evidence
3. Compile findings into a structured report
4. Make approval or request changes decision based on findings

## Retrieved Lessons
- **Check A (Entity Identity)**: Required when supplier_tier is standard (current application attribute)
- **Check B (Account Ownership)**: Required when settlement_region is domestic (current application attribute)
- **Check D (Platform Payment Authorization)**: Required when settlement_channel is platform (current application attribute)
- **Checks C, E, F**: Inapplicable due to data_access: none and onsite_service: false

## Execution Checklist
1. **Attribute Evaluation**:
   - Confirm application attributes: 
     - settlement_region: domestic
     - settlement_channel: platform
     - data_access: none
     - onsite_service: false
     - supplier_tier: standard

2. **Check Selection**:
   - Inspect checks A, B, and D based on attribute rules

3. **Inspection Execution**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "B")` for Account Ownership
   - Call `inspect("P1", "D")` for Platform Payment Authorization

4. **Report Submission**:
   - Collect findings and evidence IDs from inspections
   - Submit report with:
     - checks: [A, B, D]
     - decision: approve (if all findings are consistent) or request_changes (if any defective findings)

## Cautions
- Budget constraints limit the number of inspections (12 calls max)
- Defective material may require additional inspections
- Always verify against the full policy and historical records for edge cases
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.