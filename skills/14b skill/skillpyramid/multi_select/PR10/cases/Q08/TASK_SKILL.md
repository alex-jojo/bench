# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by conditionally inspecting checks based on public attributes (supplier_tier, settlement_channel, data_access, onsite_service, settlement_region) and making approval/changes decisions using standardized logic.

## Possible Strategies
Use attribute-based rules to select checks:
- Check B (Account ownership) when supplier_tier = premium
- Check D (Platform payment authorization) when settlement_channel = platform
- Check E (Data processing terms) when data_access = personal
- Check A (Entity identity) when data_access ≠ none
- Check C (Direct settlement documents) when settlement_channel = direct
- Check F (Onsite staff credentials) when onsite_service = true

## Retrieved Lessons
- From *supplier-application-review-process*: Use attribute-based conditional logic for check applicability
- From *multi-select-pr10-r10*: Premium tier triggers Check B; platform channel triggers Check D
- From *multi-select-pr10-r02*: Data_access = personal triggers Check E; onsite_service = false excludes Check F
- From *multi-select-pr10-r16*: Check A applies when data_access ≠ none

## Execution Checklist
1. **Identify attributes**: settlement_channel = platform, data_access = personal, supplier_tier = premium, onsite_service = false
2. **Select applicable checks**: A, B, D, E
3. **Inspect checks**:
   - Call `inspect(application_id, "A")` for Entity identity
   - Call `inspect(application_id, "B")` for Account ownership
   - Call `inspect(application_id, "D")` for Platform payment authorization
   - Call `inspect(application_id, "E")` for Data processing terms
4. **Compile findings**: Aggregate findings and evidence IDs from successful inspections
5. **Make decision**:
   - Use `approve` if all applicable checks are consistent
   - Use `request_changes` if any finding is defective
6. **Submit report**: Use `submit_report` with findings and decision

## Cautions
- Check A's applicability is conditionally based on data_access ≠ none (current case: personal)
- Check B is required for premium tier (current case: premium)
- Check D is required for platform channel (current case: platform)
- Check E is required for personal data access (current case: personal)
- Check F is excluded due to onsite_service = false
- Avoid assuming check requirements beyond two attributes
- Verify Check A's applicability with additional data if needed

Current observations and environment feedback always override this skill.