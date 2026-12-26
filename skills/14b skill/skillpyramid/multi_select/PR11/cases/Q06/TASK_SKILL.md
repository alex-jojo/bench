# Supplier Application Review Policy Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by mapping checks (A-F) to public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submitting a compliance report.

## Possible Strategies
1. **Attribute Mapping**: Use observed patterns to determine which checks apply based on the five public attributes.
2. **Conditional Inspection**: Inspect only checks that match attribute conditions (e.g., Check D when settlement_channel is platform).
3. **Findings Compilation**: Collect findings and evidence IDs from inspections.
4. **Decision Logic**: Approve if all applicable checks are consistent; request changes if any finding is defective.

## Retrieved Lessons
- **supplier-review-policy-based-on-public-attributes**: Methodology for determining check applicability based on public attributes.
- **multi-select-pr11-r12**: Attribute-based check determination for settlement_region, settlement_channel, data_access.
- **multi-select-pr11-r10**: Check A applicability when settlement_region is domestic.

## Execution Checklist
1. **Identify Attributes**: Extract settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier from the application.
2. **Map Applicable Checks**:
   - **Check A**: Applicable when settlement_region is domestic (observed in R10).
   - **Check D**: Applicable when settlement_channel is platform (observed in R12).
3. **Inspect Checks**:
   - Call `inspect(application_id, "A")` for Check A.
   - Call `inspect(application_id, "D")` for Check D.
4. **Compile Findings**:
   - Use the returned `finding` and `evidence_id` from each inspection.
5. **Submit Report**:
   - If both findings are consistent, set decision to `approve`.
   - If any finding is defective (e.g., `platform_authorization_invalid`), set decision to `request_changes`.

## Cautions
- **Unresolved Dependencies**: Check A/B applicability for standard tier is uncertain; inspect based on observed patterns.
- **No Attribute Overlap**: Do not assume check applicability based solely on check name matching an attribute.
- **Complete Inspection**: Continue inspecting all applicable checks even if material defects are found.

Current observations and environment feedback always override this skill.