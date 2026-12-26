# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks (A-F) for supplier applications based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), collect findings, and submit reports.

## Possible Strategies
1. **Attribute-Driven Check Selection**: Use provisional rules from historical data to determine applicable checks:
   - Check A (Entity Identity): Always required (per R05), but may depend on supplier_tier (R13).
   - Check B (Account Ownership): Required when settlement_channel = platform (R05), but data_access may influence applicability (R13).
   - Check C (Direct Settlement Documents): Required when settlement_channel = direct (R05).
   - Check D (Platform Payment Authorization): Required when settlement_channel = platform (R05).
   - Check E (Data Processing Terms): Required when data_access ≠ none (R06, R03).
   - Check F (Onsite Staff Credentials): Required when onsite_service = true (R06, R03).

2. **Conditional Inspection**: Use `inspect(application_id, check_id)` for each applicable check identified by attributes.

3. **Report Submission**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; use `request_changes` if any defective findings exist.

## Retrieved Lessons
- **supplier-review-policy-framework**: Hierarchical framework for attribute-driven conditional checks.
- **multi-select-pr03-r13**: Check A may be required for premium tiers; Check E is required for anonymous/personal data access.
- **multi-select-pr03-r06**: Check E is required for anonymous/personal data access; Check F is required for onsite_service = true.
- **multi-select-pr03-r03**: Check C is not required for direct settlement_channel; Check E is not required for data_access = none.
- **multi-select-pr03-r05**: Check A is always required; Check B/E are required for data_access = personal; Check C/D are tied to settlement_channel.

## Execution Checklist
1. **Identify Public Attributes**: From the application profile:
   - settlement_region: domestic
   - settlement_channel: direct
   - data_access: anonymous
   - onsite_service: false
   - supplier_tier: premium

2. **Determine Applicable Checks**:
   - **Check A**: Always required (R05), but may depend on supplier_tier (R13). Inspect.
   - **Check B**: settlement_channel = direct → Not required (R05). Skip.
   - **Check C**: settlement_channel = direct → Required (R05). Inspect.
   - **Check D**: settlement_channel = direct → Not required (R05). Skip.
   - **Check E**: data_access = anonymous → Required (R06, R03). Inspect.
   - **Check F**: onsite_service = false → Not required (R06, R03). Skip.

3. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")`, `inspect("P1", "C")`, `inspect("P1", "E")`.

4. **Submit Report**:
   - Include findings and evidence IDs from checks A, C, and E.
   - Use `approve` if all findings are consistent; use `request_changes` if any defective findings exist (e.g., "data_terms_missing" for Check E).

## Cautions
- **Attribute Interactions**: Some checks may depend on combinations of attributes (e.g., supplier_tier + data_access).
- **Unresolved Dependencies**: Always inspect checks with unclear attribute rules until validated (e.g., Check A may depend on supplier_tier).
- **Defective Material**: Inspecting defective material may still earn reward=1 but requires reporting findings accurately.

Current observations and environment feedback always override this skill.