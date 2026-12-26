# Supplier Review Check Applicability Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier-application-review: Determine which of the six checks (A-F) are conditionally required based on the application's public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. **Attribute Evaluation**: Map each check to its applicable attribute conditions using the organization's fixed policy.
2. **Check Selection**: For each check, determine if its conditions are met by the application's attributes.
3. **Evidence Collection**: Use the `inspect` tool for applicable checks and record findings and evidence IDs.
4. **Report Compilation**: Submit a report with all applicable checks and a decision based on findings.

## Retrieved Lessons
- **supplier-review-check-applicability-policy**: Abstract pattern for determining check applicability based on public attributes.
- **multi-select-pr01-r11**: Check A applies when `data_access` is personal; Check B applies when `supplier_tier` is premium; Check E applies when `data_access` is personal.
- **multi-select-pr01-r15**: Check D applies when `settlement_channel` is platform.
- **multi-select-pr01-r09**: Check D applies when `settlement_channel` is platform; Check E applies when `data_access` is personal; Check F applies when `onsite_service` is true.
- **multi-select-pr01-r17**: Check A applies when `settlement_region` is domestic; Check B applies when `supplier_tier` is premium; Check E applies when `data_access` is personal; Check F applies when `onsite_service` is true.
- **multi-select-pr01-r02**: Check A applies when `data_access` is personal; Check D applies when `settlement_channel` is platform; Check E applies when `data_access` is personal or anonymous; Check F applies when `onsite_service` is true.

## Execution Checklist
1. **Evaluate Public Attributes**:
   - `settlement_region`: domestic
   - `settlement_channel`: platform
   - `data_access`: personal
   - `onsite_service`: false
   - `supplier_tier`: standard

2. **Determine Applicable Checks**:
   - **Check A (Entity identity)**: Applicable if `data_access` is personal or `settlement_region` is domestic. Both conditions are met.
   - **Check B (Account ownership)**: Applicable if `supplier_tier` is premium. Current tier is standard → not applicable.
   - **Check C (Direct settlement documents)**: Applicable if `settlement_channel` is direct. Current channel is platform → not applicable.
   - **Check D (Platform payment authorization)**: Applicable if `settlement_channel` is platform. Current channel is platform → applicable.
   - **Check E (Data processing terms)**: Applicable if `data_access` is personal. Current access is personal → applicable.
   - **Check F (Onsite staff credentials)**: Applicable if `onsite_service` is true. Current value is false → not applicable.

3. **Inspect Applicable Checks**:
   - Call `inspect(application_id, "A")` for Check A.
   - Call `inspect(application_id, "D")` for Check D.
   - Call `inspect(application_id, "E")` for Check E.

4. **Submit Report**:
   - Use `submit_report(application_id, report)` with:
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id` from inspections.
     - `decision`: "approve" if all findings are consistent; "request_changes" if any finding is defective.

## Cautions
- **Do not assume** check applicability based on check names (e.g., "data" in Check E does not automatically imply it applies to `data_access`).
- **Verify attributes** against the application profile before inspecting checks.
- **Complete all applicable checks** even if a defective finding is found.
- **Use only the current application_id** and avoid inspecting checks for other applications.
- **Reserve one call** for final submission to avoid exhausting the tool call budget.

Current observations and environment feedback always override this skill.