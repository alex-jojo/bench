# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by conditionally applying checks based on public attributes (supplier_tier, data_access, settlement_channel, onsite_service, settlement_region).

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical data
2. Execute inspections for each applicable check
3. Compile findings and make final approval decision

## Retrieved Lessons
- Attribute-based check applicability requires explicit mapping (supplier-application-review-abstract)
- Platform settlement_channel triggers Check D (multi-select-pr09-r17)
- Personal data_access triggers Check E (multi-select-pr09-r01)
- Standard supplier_tier may trigger Checks A and B (multi-select-pr09-r01)

## Execution Checklist
1. Identify current application attributes:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: personal
   - onsite_service: false
   - supplier_tier: standard

2. Determine applicable checks:
   - Check A: supplier_tier = standard (from R01)
   - Check B: supplier_tier = standard (from R01)
   - Check D: settlement_channel = platform (from R17)
   - Check E: data_access = personal (from R01)

3. Execute inspections:
   - inspect("P1", "A")
   - inspect("P1", "B")
   - inspect("P1", "D")
   - inspect("P1", "E")

4. Compile findings:
   - Use returned findings and evidence IDs from inspections
   - If any finding is defective, set decision to "request_changes"

5. Submit report:
   - Include all applicable checks with findings and evidence IDs
   - Use "approve" if all findings are consistent, else "request_changes"

## Cautions
- Do not assume check applicability based on check names (e.g., "platform" in Check D does not automatically imply applicability)
- Verify all applicable checks even if defects are found
- Stay within 12 call budget including submission
- Use only attributes explicitly tied to checks in the evidence

Current observations and environment feedback always override this skill.