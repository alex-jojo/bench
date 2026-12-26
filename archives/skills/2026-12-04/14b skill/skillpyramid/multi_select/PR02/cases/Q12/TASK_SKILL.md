# Supplier Review Check Applicability Based on Public Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify which supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence.

## Possible Strategies
Use the organization's fixed policy to determine check applicability based on attribute combinations. Inspect each applicable check, compile findings, and submit a report with approve or request_changes.

## Retrieved Lessons
- **supplier-review-check-applicability**: Determine check applicability based on public attributes.
- **multi-select-pr02-r04**: Map check requirements to specific attribute combinations (e.g., Check D applies when settlement_channel is platform).
- **multi-select-pr02-r06**: Inspect Check F when onsite_service is true, and consider Checks A/B if no attributes rule them out.

## Execution Checklist
1. **Identify Public Attributes**: Confirm current application has:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard

2. **Map Checks to Attributes**:
   - **Check D (Platform payment authorization)**: Apply when settlement_channel is platform.
   - **Check F (Onsite staff credentials)**: Apply when onsite_service is true.
   - **Check A (Entity identity)**: Only applies if supplier_tier is premium (not applicable here).
   - **Check B (Account ownership)**: Only applies if settlement_channel is platform AND data_access is anonymous (not applicable here).
   - **Check C (Direct settlement documents)**: Only applies if settlement_channel is direct (not applicable here).
   - **Check E (Data processing terms)**: Only applies if data_access is personal (not applicable here).

3. **Inspect Required Checks**:
   - Call `inspect("P1", "D")` to verify platform payment authorization.
   - Call `inspect("P1", "F")` to verify onsite staff credentials.

4. **Submit Report**:
   - Include findings and evidence IDs for Checks D and F.
   - If any finding is defective (e.g., platform_authorization_invalid or onsite_qualification_invalid), submit `request_changes`.
   - If all findings are consistent, submit `approve`.

## Cautions
- Do not assume Check A or B apply without explicit attribute triggers (e.g., premium tier or anonymous data access).
- Ensure all applicable checks are inspected before submission.
- Use only the current application_id (`"P1"`) in all function calls.

Current observations and environment feedback always override this skill.