# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required documentation, and submitting compliant reports with approval or request_changes decisions.

## Possible Strategies
1. Evaluate each check's applicability using attribute combinations
2. Inspect applicable checks within tool_call_budget
3. Compile findings and decide approval status based on material consistency

## Retrieved Lessons
- Use attribute-based check evaluation from multi-select-pr10-r07
- Apply direct settlement document verification when settlement_channel is direct (from multi-select-pr10-r03)
- Follow policy constraints for check dependencies (from multi-select-pr10-r13)

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity): data_access == "anonymous" ✅
   - Check B (Account Ownership): settlement_region == "overseas" AND settlement_channel == "platform" ✅
   - Check D (Platform Authorization): settlement_channel == "platform" ✅
   - Check E (Data Terms): supplier_tier == "standard" ✅
   - Check F (Onsite Credentials): onsite_service == true ✅
   - Check C (Direct Documents): settlement_channel == "direct" ❌

2. **Inspect Required Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "B")` for Account Ownership
   - Call `inspect("P1", "D")` for Platform Authorization
   - Call `inspect("P1", "E")` for Data Terms
   - Call `inspect("P1", "F")` for Onsite Credentials

3. **Submit Report**:
   - Include findings and evidence IDs from inspections
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any defective findings are found

## Cautions
- Attribute combinations may affect check applicability
- Budget constraints limit inspection depth
- Defective material requires continued inspection
- Policy requires evaluating each check independently

Current observations and environment feedback always override this skill.