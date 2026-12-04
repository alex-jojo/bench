# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional supplier application review based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and standardized logic.

## Possible Strategies
1. Identify applicable checks using public attributes
2. Execute inspect calls for each applicable check
3. Compile findings and evidence from inspections
4. Submit report with decision (approve/request_changes)

## Retrieved Lessons
- **supplier-application-review-process**: Conditional review based on public attributes
- **multi-select-pr10-r16**: Check applicability based on settlement_channel, data_access, and onsite_service
- **multi-select-pr10-r10**: Use material handles for each check during inspection

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A (Entity identity): Required when `data_access ≠ none` (current: personal)
   - Check B (Account ownership): Always required (observed in multiple trajectories)
   - Check C (Direct settlement documents): Required when `settlement_channel = direct` (current: direct)
   - Check D (Platform payment authorization): Not required (current: direct settlement)
   - Check E (Data processing terms): Required when `data_access = personal` (current: personal)
   - Check F (Onsite staff credentials): Required when `onsite_service = true` (current: true)

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` → Evidence ID: M1
   - Call `inspect("P1", "B")` → Evidence ID: M2
   - Call `inspect("P1", "C")` → Evidence ID: M3
   - Call `inspect("P1", "E")` → Evidence ID: M5
   - Call `inspect("P1", "F")` → Evidence ID: M6

3. **Compile Findings**:
   - Use findings from each inspection (e.g., "consistent" or specific defects)
   - Map findings to evidence IDs (e.g., "consistent" → M1, M2, etc.)

4. **Submit Report**:
   - If all findings are consistent → `decision: approve`
   - If any finding is defective → `decision: request_changes`

## Cautions
1. Some checks may not be applicable if required attributes are missing
2. Must complete inspections even if defects are found
3. Ensure correct mapping of findings to evidence IDs
4. Respect tool call budget limits (max 12 calls)

Current observations and environment feedback always override this skill.