# Supplier Application Check Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six standard supplier application checks (A-F) are required for a given application by evaluating public attributes and applying attribute-specific rules.

## Possible Strategies
Evaluate checks based on the following attribute-driven rules:
- **Check A (Entity identity)**: Always required (no attribute dependency)
- **Check D (Platform payment authorization)**: Required when `settlement_channel` is platform
- **Check E (Data processing terms)**: Required when `data_access` is personal or anonymous
- **Check F (Onsite staff credentials)**: Required when `onsite_service` is true

## Retrieved Lessons
- **conditional-check-application-based-on-public-attributes**: Confirms Check A is always required, Check D is platform-dependent, Check E is data-access-dependent, and Check F is onsite-service-dependent.
- **multi-select-pr09-r07**: Clarifies Check E is inapplicable when `data_access: none` but applicable for `anonymous`.
- **multi-select-pr09-r05**: Suggests Check A may be tier-dependent, but the framework prioritizes "always required" per the policy.

## Execution Checklist
1. **Identify applicable checks**:
   - Inspect **Check A** (always required)
   - Inspect **Check D** (`settlement_channel: platform`)
   - Inspect **Check E** (`data_access: anonymous`)
   - Inspect **Check F** (`onsite_service: true`)

2. **Use the `inspect()` function** for each applicable check, recording:
   - `check_id`
   - `finding` (e.g., "consistent", "platform_authorization_invalid")
   - `evidence_id` from the tool response

3. **Compile findings** into a report:
   - Include only checks with confirmed applicability (reward = 1)
   - Use `approve` if all findings are "consistent"
   - Use `request_changes` if any finding is defective

4. **Submit report** using `submit_report()` with:
   - `application_id`: "P1"
   - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`
   - `decision`: "approve" or "request_changes" based on findings

## Cautions
- **Check A** is always required, but its material validity (e.g., "subject_identity_mismatch") does not affect its inclusion in the report.
- **Check B and C** are not applicable for this application based on current attributes (`supplier_tier: standard`, `data_access: anonymous`, `settlement_channel: platform`).
- **Material defects** (e.g., "platform_authorization_invalid") must still be reported but do not override applicability.
- Ensure **no duplicate checks** are included in the report, as this reduces report credit.

Current observations and environment feedback always override this skill.