# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which supplier application checks (A-F) are applicable based on the supplier's public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), execute inspections, and submit a report with findings and a decision.

## Possible Strategies
1. **Attribute Mapping**: Use the organization's fixed policy to map each check to its relevant attributes (e.g., Check B for platform settlement_channel).
2. **Conditional Inspection**: Inspect checks based on attribute values (e.g., inspect Check B if settlement_channel is platform).
3. **Report Compilation**: Include findings from all applicable checks and use `request_changes` if any defective findings exist.

## Retrieved Lessons
- **supplier-review-policy-framework**: Checks are conditionally applied based on attributes, with unresolved dependencies requiring inspection.
- **multi-select-pr03-r09**: Check B and D are required if settlement_channel is platform; Check A is required if supplier_tier is premium.
- **multi-select-pr03-r13**: Check E is inapplicable if data_access is none; Check F is required if onsite_service is true.

## Execution Checklist
1. **Identify Public Attributes**: settlement_region (domestic), settlement_channel (platform), data_access (none), onsite_service (false), supplier_tier (standard).
2. **Determine Applicable Checks**:
   - **Check B (Account ownership)**: Required if settlement_channel is platform (current value: platform).
   - **Check D (Platform payment authorization)**: Required if settlement_channel is platform (current value: platform).
   - **Check A (Entity identity)**: Unresolved for standard tier; inspect only if policy mandates it.
   - **Check E (Data processing terms)**: Inapplicable if data_access is none (current value: none).
   - **Check F (Onsite staff credentials)**: Required if onsite_service is true (current value: false).
   - **Check C (Direct settlement documents)**: Unresolved; not required for platform settlement_channel.
3. **Inspect Applicable Checks**:
   - Call `inspect(application_id, "B")` and `inspect(application_id, "D")`.
   - Collect findings and evidence IDs from each inspection.
4. **Submit Report**:
   - Include only applicable checks (B and D) with their findings and evidence IDs.
   - Use `approve` if all findings are consistent; use `request_changes` if any defective findings exist (e.g., account_owner_mismatch or platform_authorization_invalid).

## Cautions
- **Attribute Dependencies**: Ensure checks are applied based on the organization's policy (e.g., Check A may require further validation for standard tier).
- **Unresolved Checks**: Inspect checks with unclear dependencies (e.g., Check A) if policy mandates it.
- **Defective Material**: Even if a check is inapplicable, inspect it if the material is defective (reward=1).

Current observations and environment feedback always override this skill.