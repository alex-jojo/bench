# Supplier Application Check Eligibility

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six checks (A-F) are applicable to the current supplier application based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Attribute Mapping**: Map each check to its applicable attribute conditions using observed patterns:
   - Check C: settlement_channel == "direct"
   - Check D: settlement_channel == "platform" (with potential data_access dependency)
   - Check E: data_access != "none"
   - Check F: onsite_service == "true"
   - Check A/B: supplier_tier == "premium" (provisional)

2. **Conditional Inspection**: Use `inspect()` for checks matching attribute conditions.

3. **Findings Compilation**: Collect findings and evidence IDs from inspections.

4. **Decision Logic**: 
   - `approve` if all applicable checks are consistent
   - `request_changes` if any finding is defective

## Retrieved Lessons
- **supplier-review-policy-based-on-public-attributes**: Provides methodology for attribute-based check evaluation.
- **multi-select-pr11-r12**: Contains keyword patterns for settlement_channel/platform and onsite_service relationships.

## Execution Checklist
1. **Identify Attributes**: Extract the five public attributes from the application:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard

2. **Determine Applicable Checks**:
   - **Check F**: onsite_service is true → applicable
   - **Check D**: settlement_channel is platform → applicable (provisional, based on R10 and R12)
   - **Check E**: data_access is none → not applicable
   - **Check C**: settlement_channel is platform → not applicable
   - **Check A/B**: supplier_tier is standard → not applicable (based on R12)

3. **Inspect Applicable Checks**:
   - Use `inspect(application_id, "D")` and `inspect(application_id, "F")`

4. **Compile Findings**:
   - Record `finding` and `evidence_id` from each inspection.

5. **Submit Report**:
   - Include only applicable checks (D and F) with their findings and evidence IDs.
   - If any finding is defective (e.g., `platform_authorization_invalid` or `onsite_qualification_invalid`), set `decision=request_changes`. Otherwise, `decision=approve`.

## Cautions
- **Unresolved Dependencies**: Check A/B applicability is provisional and may depend on untested conditions (e.g., `supplier_tier`).
- **Data Access**: Check E is not applicable when data_access is "none".
- **Platform Channel**: Check D's applicability when settlement_channel is "platform" depends on data_access (provisional, based on R12).
- **Budget Constraints**: Use the 12-call limit to inspect all applicable checks and submit the report.

Current observations and environment feedback always override this skill.