# Supplier Application Review Policy (Attribute-Based)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of six supplier application checks (A-F) are required based on combinations of five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Map checks A-F to their attribute dependencies using observed patterns from historical trajectories.
2. Identify applicable checks using the current application's public attributes.
3. Execute inspections for each applicable check using the inspect tool.
4. Aggregate findings and evidence IDs from inspections.
5. Make a final decision (approve or request_changes) based on inspection results.

## Retrieved Lessons
- **supplier-application-review-policy-attribute-based**: Attribute-based conditional check mapping. Checks are conditionally required based on specific attribute combinations.
- **multi-select-pr05-r02**: Check A applies when data_access is personal; Check B applies when supplier_tier is premium (untested for standard); Check C applies when settlement_channel is direct; Check D applies when settlement_channel is platform; Check E applies when data_access is personal; Check F applies when onsite_service is true.
- **multi-select-pr05-r18**: Check A is required when data_access ≠ none; Check B is required when supplier_tier = standard; Check D is required when settlement_channel = platform; Check E is required when data_access = personal.

## Execution Checklist
1. **Identify attributes** from the application profile:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: personal
   - onsite_service: false
   - supplier_tier: standard

2. **Select applicable checks** based on attribute conditions:
   - **Check A**: Required when data_access ≠ none (personal) ✅
   - **Check B**: Required when supplier_tier = standard ✅
   - **Check C**: Required when settlement_channel = direct ❌
   - **Check D**: Required when settlement_channel = platform ✅
   - **Check E**: Required when data_access = personal ✅
   - **Check F**: Required when onsite_service = true ❌

3. **Inspect all applicable checks** (A, B, D, E) using the inspect tool:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "B")`
   - Call `inspect("P1", "D")`
   - Call `inspect("P1", "E")`

4. **Submit report** with findings and evidence IDs:
   - Use `submit_report("P1", { "checks": [ { "check_id": "A", "finding": "...", "evidence_id": "..." }, ... ], "decision": "approve" })` if all findings are consistent.
   - Use `submit_report("P1", { "checks": [...], "decision": "request_changes" })` if any finding is defective.

## Cautions
- **Check B**: Historical data is conflicting (some suggest it applies only to premium tiers). Current rule from multi-select-pr05-r18 indicates it applies to standard tiers, but this may require further validation.
- **Check A**: May always apply when data_access is personal, but no attribute dependency is confirmed.
- **Check D and E**: Confirmed to apply based on current attributes (platform channel and personal data access).
- **Check C and F**: Not applicable in this case (direct channel and false onsite_service), but must be explicitly ruled out in the report.
- **Defective Material**: If any inspection returns a defective finding (e.g., `platform_authorization_invalid` or `data_terms_missing`), the decision must be `request_changes`.

Current observations and environment feedback always override this skill.