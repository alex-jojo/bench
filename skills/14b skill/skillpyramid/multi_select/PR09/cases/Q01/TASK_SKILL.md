# Supplier Application Review with Attribute-Based Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by conditionally applying checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. **Identify Application Attributes**: Extract the five public attributes from the application profile.
2. **Map Attributes to Checks**: Use attribute values to determine which checks are applicable based on observed rules (e.g., data_access=anonymous → Check A/B applicable).
3. **Conditional Inspection**: For each applicable check, call `inspect(application_id, check_id)` and record findings/evidence.
4. **Compile Findings**: Aggregate all applicable checks with their findings and evidence IDs.
5. **Submit Report**: Use `submit_report` with:
   - All applicable checks (with findings and evidence IDs)
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective

## Retrieved Lessons
- **supplier-application-review-abstract**: Emphasizes attribute-based check applicability and the need to avoid assumptions about check requirements.
- **multi-select-pr09-r19/r02/r12/r13/r17**: Highlight specific attribute combinations (e.g., data_access=anonymous, settlement_channel=platform, onsite_service=true) that may trigger checks like A/B/F.

## Execution Checklist
1. **Identify Attributes**: Confirm the application's attributes:
   - settlement_region: overseas
   - settlement_channel: platform
   - data_access: anonymous
   - onsite_service: true
   - supplier_tier: standard

2. **Determine Applicable Checks**:
   - **Check A (Entity identity)**: Applicable when data_access ≠ "none" → Apply
   - **Check B (Account ownership)**: Applicable when data_access ≠ "none" → Apply
   - **Check C (Direct settlement documents)**: Only applicable when settlement_channel = "direct" → Skip
   - **Check D (Platform payment authorization)**: Requires settlement_channel = "platform" AND data_access = "personal" → Skip
   - **Check E (Data processing terms)**: Only applicable when data_access = "personal" → Skip
   - **Check F (Onsite staff credentials)**: Applicable when onsite_service = true → Apply

3. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "B")`
   - Call `inspect("P1", "F")`

4. **Compile Findings**:
   - For each check, record the `finding` (e.g., "consistent", "account_owner_mismatch") and `evidence_id` from the inspection results.

5. **Submit Report**:
   - If all findings are "consistent", set decision to "approve".
   - If any finding is defective (e.g., "account_owner_mismatch"), set decision to "request_changes".

## Cautions
- **No Assumptions from Check Names**: Check D's name ("platform") does not automatically imply applicability when settlement_channel = "platform".
- **All Checks Must Be Evaluated**: Continue inspecting all applicable checks even if a defective finding is discovered.
- **Environment Feedback Overrides Static Rules**: Use real-time inspection results (e.g., `inspect()` outputs) to determine findings, not pre-defined rules.

Current observations and environment feedback always override this skill.