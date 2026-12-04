# Supplier Application Review with Conditional Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based conditional checks and submit a structured report.

## Possible Strategies
1. Map each check (A-F) to its required attributes using the organization's policy.
2. For the current supplier profile, determine which checks are applicable based on attribute values.
3. Use the inspect tool to evaluate each applicable check, collecting findings and evidence IDs.
4. Submit a report with all applicable checks and a decision to approve or request changes.

## Retrieved Lessons
- **supplier-application-review-policy-attribute-based**: Each check is a Boolean function of up to two attributes (e.g., data_access for check E, onsite_service for check F).
- **multi-select-pr05-r18**: Conditional checks for settlement_region (domestic/overseas) and settlement_channel (direct/platform) influence applicability of checks C and D.
- **multi-select-pr05-r03**: Domestic settlement_region may require specific document validation for check C.

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check C (Direct settlement documents): Required if settlement_channel is "direct" (current profile: direct).
   - Check E (Data processing terms): Required if data_access is "personal" (current profile: personal).
   - Check F (Onsite staff credentials): Required if onsite_service is "true" (current profile: true).
   - Check A (Entity identity): Required if data_access is not "none" (current profile: personal).
   - Check B (Account ownership): Required if supplier_tier is "standard" (current profile: standard).

2. **Inspect Applicable Checks**:
   - Call `inspect(application_id="P1", check_id="A")` to verify entity identity.
   - Call `inspect(application_id="P1", check_id="B")` to confirm account ownership.
   - Call `inspect(application_id="P1", check_id="C")` to validate direct settlement documents.
   - Call `inspect(application_id="P1", check_id="E")` to ensure data processing terms are complete.
   - Call `inspect(application_id="P1", check_id="F")` to verify onsite staff credentials.

3. **Compile Report**:
   - Include findings and evidence IDs from checks A, B, C, E, and F.
   - If any finding is defective (e.g., "direct_settlement_material_invalid", "onsite_qualification_invalid"), use `request_changes` as the decision.
   - If all findings are "consistent", use `approve` as the decision.

4. **Submit Report**:
   - Use `submit_report(application_id="P1", report={...})` with checks and decision.
   - Ensure no duplicate checks and all applicable checks are included.

## Cautions
- Only inspect checks applicable to the current supplier profile attributes.
- Do not assume material validity; use inspection findings to determine consistency.
- Reserve one call for submission to avoid exceeding the 12-call budget.
- If any check finding is defective, continue inspecting remaining checks before submitting.