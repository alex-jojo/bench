# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Inspect checks based on attribute combinations.
2. Apply checks A-F if their conditions match the application's attributes.
3. Submit a report with findings and decision (approve or request_changes).

## Retrieved Lessons
- **Check B (Account Ownership)**: Required if `onsite_service` is true. (multi-select-pr12-r15)
- **Check E (Data Processing Terms)**: Required if `data_access` is personal. (multi-select-pr12-r12)
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service` is true. (multi-select-pr12-r15)
- **Check A (Entity Identity)**: Always required, but applicability depends on non-public data. (multi-select-pr12-r09)
- **Check C (Direct Settlement Documents)**: Not required if `settlement_channel` is direct. (multi-select-pr12-r15)
- **Check D (Platform Payment Authorization)**: Not required if `settlement_channel` is direct. (multi-select-pr12-r15)

## Execution Checklist
1. **Check B (Account Ownership)**: 
   - **Action**: `inspect("P1", "B")`
   - **Check**: `onsite_service` is true.
   - **Expected Finding**: Consistent if entity IDs match.

2. **Check E (Data Processing Terms)**: 
   - **Action**: `inspect("P1", "E")`
   - **Check**: `data_access` is personal.
   - **Expected Finding**: Consistent if terms are present.

3. **Check F (Onsite Staff Credentials)**: 
   - **Action**: `inspect("P1", "F")`
   - **Check**: `onsite_service` is true.
   - **Expected Finding**: Consistent if credentials are valid.

4. **Check A (Entity Identity)**: 
   - **Action**: `inspect("P1", "A")`
   - **Check**: Always required, but depends on non-public data (applicant name).
   - **Expected Finding**: Consistent if names match.

## Cautions
- **Check A**: May involve non-public data (e.g., name), conflicting with policy that checks depend on public attributes.
- **Check C/D**: Not required if `settlement_channel` is direct.
- **Check E**: Applicable only if `data_access` is personal.
- **Check F**: Applicable only if `onsite_service` is true.
- **Uninspected Checks**: Do not include in report unless explicitly applicable.

Current observations and environment feedback always override this skill.