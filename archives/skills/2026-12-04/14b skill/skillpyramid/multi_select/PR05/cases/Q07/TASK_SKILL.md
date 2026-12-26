# Supplier Application Review Policy (PR01_multi_v1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based conditional checks for settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Map each check (A-F) to the application's attributes using the fixed review policy
2. Execute inspect calls for all checks in any order
3. Compile findings and evidence IDs from inspection results
4. Decide approval based on material consistency across all checks

## Retrieved Lessons
- Attribute-based conditional checks require evaluating each check against the application's settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier values
- When data_access=none, data processing terms (check E) may not be required
- For settlement_channel=direct, direct settlement documents (check C) must be validated
- Onsite_service=true requires verification of onsite staff credentials (check F)
- Supplier_tier=standard may have different requirements than premium

## Execution Checklist
1. Use inspect(P1, B) to check account ownership (supplier_tier=standard triggers this check)
2. Use inspect(P1, C) for direct settlement documents (settlement_channel=direct triggers this check)
3. Use inspect(P1, F) for onsite staff credentials (onsite_service=true triggers this check)
4. Compile findings and evidence IDs from all inspections
5. Submit report with approve if all findings are consistent, otherwise request_changes

## Cautions
- Must not exceed 12 tool calls including submission
- Must use current application_id P1 for all calls
- Must include all applicable checks exactly once in the report
- Must handle defective material correctly (defective material still requires inspection)
- Must reserve one call for final submission

Current observations and environment feedback always override this skill.