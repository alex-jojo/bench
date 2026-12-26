# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using a fixed policy that evaluates checks (A-F) against the application's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Identify checks that depend on the application's attributes (e.g., platform payment authorization for platform settlement_channel).
2. Use the `inspect` tool to evaluate each applicable check.
3. Compile findings and evidence IDs from inspections.
4. Submit a report with `approve` if all applicable checks are consistent; otherwise, use `request_changes`.

## Retrieved Lessons
- **multi-select-pr08-r15**: Keywords like "access," "platform," "personal," and "region" indicate checks E (data processing terms) and D (platform payment authorization) are likely applicable when data_access is personal and settlement_channel is platform.
- **multi-select-pr08-r05**: Emphasizes evaluating checks based on attributes like settlement_region, settlement_channel, and data_access, aligning with checks D and E for this application.

## Execution Checklist
1. **Inspect Check D (Platform Payment Authorization)**: Applicable because settlement_channel is platform. Use `inspect("P1", "D")`.
2. **Inspect Check E (Data Processing Terms)**: Applicable because data_access is personal. Use `inspect("P1", "E")`.
3. **Ignore Inapplicable Checks**: 
   - **Check C** is not applicable (settlement_channel is platform, not direct).
   - **Check F** is not applicable (onsite_service is false).
   - **Checks A and B** may require additional context but are not directly tied to the given attributes.
4. **Compile Findings**: Use the returned `finding` and `evidence_id` from inspections.
5. **Submit Report**: If all findings are consistent, use `submit_report("P1", { "checks": [...], "decision": "approve" })`. If any finding is defective (e.g., `platform_authorization_invalid` or `data_terms_missing`), use `request_changes`.

## Cautions
- **Attribute-Based Applicability**: Only checks D and E are directly tied to the given attributes. Others (A, B, F) may require additional context not provided in the current profile.
- **Defective Material**: Even if material is defective, inspect it to earn reward points and ensure completeness.
- **Budget Constraints**: Limit inspections to 11 calls, reserving one for `submit_report`.

Current observations and environment feedback always override this skill.