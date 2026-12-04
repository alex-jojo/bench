# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional evaluation of supplier application checks based on public attributes (supplier_tier, settlement_channel, data_access, onsite_service, settlement_region) using attribute-based rules.

## Possible Strategies
1. Map each check to its relevant attributes using observed patterns from historical trajectories
2. Determine applicability based on current profile values
3. Execute inspections for applicable checks using the `inspect` tool
4. Generate a report with findings and decision using `submit_report`

## Retrieved Lessons
- **supplier-application-review-process**: High-level pattern for conditional review based on public attributes
- **multi-select-pr10-r16**: Provisional skill showing Check D applies for platform settlements, Check B applies for standard tiers, and Check A applies when data_access ≠ none
- **multi-select-pr10-r02**: Check B required when supplier_tier is premium, Check C not required for direct settlements, Check E required for personal data access

## Execution Checklist
1. **Extract Public Attributes**: 
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: false
   - supplier_tier: standard

2. **Determine Applicable Checks**:
   - **Check B (Account ownership)**: Always required (observed in standard tier)
   - **Check D (Platform payment authorization)**: Required when settlement_channel = platform
   - **Check A (Entity identity)**: Not required (data_access = none)
   - **Check C (Direct settlement documents)**: Not required (settlement_channel = platform)
   - **Check E (Data processing terms)**: Not required (data_access = none)
   - **Check F (Onsite staff credentials)**: Not required (onsite_service = false)

3. **Inspect Applicable Checks**:
   - Call `inspect("P1", "B")` for account ownership verification
   - Call `inspect("P1", "D")` for platform payment authorization

4. **Compile Findings**:
   - Use returned `finding` and `evidence_id` values from inspections
   - Include only applicable checks in the report

5. **Make Decision**:
   - `approve` if all applicable checks are consistent
   - `request_changes` if any defective finding is detected

## Cautions
- Check B's applicability for standard tiers is based on limited historical data
- Check D's rule for platform settlements is confirmed but needs validation for other channels
- Avoid assuming checks are always required without attribute-based justification
- Ensure all applicable checks are evaluated even if defects are found

Current observations and environment feedback always override this skill.