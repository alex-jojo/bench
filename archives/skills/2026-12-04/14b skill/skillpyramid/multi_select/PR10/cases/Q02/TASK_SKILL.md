# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by conditionally inspecting checks based on public attributes (supplier_tier, settlement_channel, data_access, onsite_service, settlement_region) and making approval/changes decisions using standardized logic.

## Possible Strategies
1. Identify applicable checks based on current application attributes:
   - Check A (Entity identity) when data_access ≠ none
   - Check B (Account ownership) when supplier_tier = premium
   - Check C (Direct settlement documents) when settlement_channel = direct
   - Check D (Platform payment authorization) when settlement_channel = platform
   - Check E (Data processing terms) when data_access = personal
   - Check F (Onsite staff credentials) when onsite_service = true

2. Execute inspections for applicable checks using `inspect(application_id, check_id)`

3. Compile findings and evidence IDs from successful inspections

4. Make decision:
   - `approve` if all applicable checks are consistent
   - `request_changes` if any defective finding is detected

## Retrieved Lessons
- **supplier-application-review-process**: High-level pattern for conditional supplier application review based on public attributes
- **multi-select-pr10-r10**: Check B applies when supplier_tier = premium; Check C applies when settlement_channel = direct; Check A applies when data_access ≠ none
- **multi-select-pr10-r16**: Check A applies when data_access ≠ none; Check B is always inspected; Check C does not apply when settlement_channel = platform
- **multi-select-pr10-r05**: Check F applies when onsite_service = true; Check D applies when settlement_channel = platform
- **multi-select-pr10-r02**: Check B is required when supplier_tier = premium; Check C is not required when settlement_channel = direct; Check E is required when data_access = personal
- **multi-select-pr10-r09**: Check A applies when data_access ≠ none; Check B applies when data_access = personal; Check C applies when settlement_channel = direct

## Execution Checklist
1. **Identify applicable checks** based on current attributes:
   - `settlement_channel: direct` → Check C applies
   - `data_access: anonymous` (≠ none) → Check A applies
   - `supplier_tier: premium` → Check B applies
   - `onsite_service: false` → Check F does not apply
   - `data_access: anonymous` (≠ personal) → Check E does not apply
   - `settlement_channel: direct` → Check D does not apply

2. **Execute inspections** for applicable checks (A, B, C):
   - Call `inspect("P1", "A")` for Entity identity
   - Call `inspect("P1", "B")` for Account ownership
   - Call `inspect("P1", "C")` for Direct settlement documents

3. **Compile findings**:
   - Use findings and evidence IDs from successful inspections
   - If any check returns a defective finding (e.g., "direct_settlement_material_invalid", "account_owner_mismatch"), include in report

4. **Make decision**:
   - If all applicable checks are consistent → `approve`
   - If any defective finding exists → `request_changes`

5. **Submit report** using `submit_report("P1", report)` with:
   - All applicable checks (A, B, C)
   - Their findings and evidence IDs
   - Decision based on inspection outcomes

## Cautions
- Must strictly follow the 12-call budget limit
- Must use only the provided `inspect` and `submit_report` functions
- Must not assume material consistency without explicit inspection
- Must handle both direct and platform settlement channels appropriately
- Must account for data_access levels (none, anonymous, personal) in check applicability
- Must not include checks not triggered by attribute conditions (e.g., Check D for direct channel)
- Must handle unresolved cases with caution (e.g., Check A's dependency on attributes)

Current observations and environment feedback always override this skill.