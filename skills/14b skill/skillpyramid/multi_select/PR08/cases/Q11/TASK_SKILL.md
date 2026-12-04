# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks (A-F) based on settlement_channel, data_access, and onsite_service attributes. Submit a report with findings and a decision to approve or request changes.

## Possible Strategies
1. **Attribute-based check selection**: 
   - Check C (Direct settlement documents) if `settlement_channel` is "direct"
   - Check E (Data processing terms) if `data_access` is "anonymous" or "personal"
   - Check F (Onsite staff credentials) if `onsite_service` is true
   - Always inspect Check A (Entity identity) and Check B (Account ownership) pending validation
2. **Inspection execution**: 
   - Use `inspect(application_id, check_id)` for each applicable check
   - Collect findings and evidence IDs from successful inspections
3. **Report submission**: 
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any finding is defective, otherwise `approve`

## Retrieved Lessons
- **conditional-supplier-check-application**: Attribute-based check selection logic (e.g., Check C for "direct" settlement_channel, Check E for "anonymous" data_access)
- **multi-select-pr08-r19**: Check A and B may be always required but require further validation; Check C, E, F are conditionally required based on attributes

## Execution Checklist
1. **Identify attributes** from the application profile:
   - `settlement_channel`: direct (trigger Check C)
   - `data_access`: anonymous (trigger Check E)
   - `onsite_service`: false (exclude Check F)
   - `supplier_tier`: standard (no direct check dependency)
   - `settlement_region`: overseas (no direct check dependency)

2. **Select applicable checks**:
   - **Check C**: Required due to `settlement_channel = direct`
   - **Check E**: Required due to `data_access = anonymous`
   - **Check A and B**: Always inspect pending validation (provisional requirement)
   - **Check D and F**: Exclude based on current attributes

3. **Inspect checks** using `inspect(application_id, check_id)`:
   - For Check A, B, C, E
   - Collect findings and evidence IDs from each inspection

4. **Compile report**:
   - Include all applicable checks (A, B, C, E) with findings and evidence IDs
   - Set decision to `request_changes` if any finding is defective (e.g., Check F's `onsite_qualification_invalid` if applicable)
   - Use `submit_report(application_id, report)` to finalize

## Cautions
- **Check A and B**: May require further validation to confirm if they are always required or conditional on other attributes (e.g., `supplier_tier`)
- **Check D**: Not applicable for this application but may be required for `settlement_channel = platform`
- **Check F**: Excluded due to `onsite_service = false` but may be required if `onsite_service = true` in other cases
- **Defective findings**: Always trigger `request_changes` even if other checks are consistent

Current observations and environment feedback always override this skill.