# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based checks for settlement, data access, and service requirements.

## Possible Strategies
1. Map each check (A-F) to its required attributes
2. Use inspect() for each applicable check based on current profile
3. Aggregate findings and determine approval status
4. Submit final report with evidence

## Retrieved Lessons
- multi-select-pr12-r04: Check applicability depends on settlement_channel (direct) and data_access (personal)
- multi-select-pr12-r11: Direct settlement requires document validation (check C)
- multi-select-pr12-r18: Onsite service requires staff credential verification (check F)

## Execution Checklist
1. **Check A (Entity identity):** 
   - Confirm data_access is personal
   - Run `inspect("P1", "A")` to verify name match
   - Evidence ID: M1

2. **Check B (Account ownership):** 
   - Confirm data_access is personal
   - Run `inspect("P1", "B")` to verify entity ID match
   - Evidence ID: M2

3. **Check C (Direct settlement documents):** 
   - Confirm settlement_channel is direct
   - Run `inspect("P1", "C")` to verify document validity
   - Evidence ID: M3

4. **Check E (Data processing terms):** 
   - Confirm data_access is personal
   - Run `inspect("P1", "E")` to verify terms completeness
   - Evidence ID: M5

5. **Check F (Onsite staff credentials):** 
   - Confirm onsite_service is true
   - Run `inspect("P1", "F")` to verify staff credentials
   - Evidence ID: M6

6. **Aggregate Findings:**
   - Collect findings from all inspections
   - If any finding is defective (e.g., "subject_identity_mismatch", "direct_settlement_material_invalid"), set decision to `request_changes`

7. **Submit Report:**
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`
   - Include all applicable checks with their findings and evidence IDs

## Cautions
- Do not assume checks apply based on option names
- Always verify attribute conditions before inspecting
- Complete all applicable checks even with defects
- Respect tool_call_budget limits (max 12 calls)

Current observations and environment feedback always override this skill.