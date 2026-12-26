# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by conditionally inspecting checks based on public attributes (supplier_tier, settlement_channel, data_access, onsite_service, settlement_region) and making approval/changes decisions using standardized logic.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical data
2. Inspect each applicable check using the `inspect` function
3. Compile findings and evidence IDs from inspections
4. Submit a report with findings and a decision to approve or request changes

## Retrieved Lessons
- **supplier-application-review-process**: High-level pattern for conditional supplier application review based on public attributes
- **multi-select-pr10-r10**: Provisional Skill for Supplier Application Review with access, anonymous, application, channel, data, direct, region, report, review, settlement, standard, submit, supplier, tier relevance
- **multi-select-pr10-r16**: Provisional Skill for Supplier Application Review with attribute-based check applicability rules

## Execution Checklist
1. **Identify applicable checks** based on current attributes:
   - **Check A (Entity identity)**: Required if `data_access ≠ none` (current: anonymous → applicable)
   - **Check B (Account ownership)**: Always required (based on multi-select-pr10-r16)
   - **Check C (Direct settlement documents)**: Required if `settlement_channel = direct` (current: direct → applicable)
   - **Check D (Platform payment authorization)**: Not applicable (current: direct channel)
   - **Check E (Data processing terms)**: Not applicable (current: anonymous data access)
   - **Check F (Onsite staff credentials)**: Not applicable (current: onsite_service = false)

2. **Inspect applicable checks** using `inspect(application_id, check_id)`:
   - For Check A: `inspect("P1", "A")`
   - For Check B: `inspect("P1", "B")`
   - For Check C: `inspect("P1", "C")`

3. **Compile findings** from inspections:
   - Include `finding` and `evidence_id` from each inspection result

4. **Submit report** using `submit_report(application_id, report)`:
   - Include only applicable checks (A, B, C)
   - Use `decision: approve` if all findings are consistent
   - Use `decision: request_changes` if any finding is defective

## Cautions
- Check applicability depends on up to two attributes; ensure all checks are evaluated based on current attributes
- Must inspect all applicable checks even if defects are found
- Use only current action space commands (`inspect`, `submit_report`)
- Conflicting historical data may require additional validation (e.g., Check B's applicability for standard tier)

Current observations and environment feedback always override this skill.