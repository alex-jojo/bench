# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on profile attributes and submitting a report with findings.

## Possible Strategies
1. Identify applicable checks based on profile attributes (settlement_channel, data_access, onsite_service).
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and evidence IDs from inspections.
4. Submit a report with `approve` if all applicable checks are consistent, or `request_changes` if any are defective.

## Retrieved Lessons
- **Check C** applies only when `settlement_channel == "direct"`.
- **Check D** applies when `settlement_channel == "platform"`.
- **Check E** applies when `data_access == "personal"`.
- **Check F** applies when `onsite_service == true`.
- **Checks A and B** lack clear attribute dependencies but were applied in some cases (e.g., entity identity mismatch, account owner mismatch).

## Execution Checklist
1. **Identify attributes**:
   - `settlement_channel`: platform
   - `data_access`: personal
   - `onsite_service`: false
   - `settlement_region`: domestic
   - `supplier_tier`: standard

2. **Determine applicable checks**:
   - **Check D** (Platform payment authorization): `settlement_channel == "platform"` → Inspect.
   - **Check E** (Data processing terms): `data_access == "personal"` → Inspect.
   - **Check C** (Direct settlement documents): `settlement_channel != "direct"` → Skip.
   - **Check F** (Onsite staff credentials): `onsite_service == false` → Skip.
   - **Checks A and B**: No clear attribute dependency → Skip unless additional evidence suggests applicability.

3. **Inspect checks**:
   - Call `inspect(application_id, "D")` for platform payment authorization.
   - Call `inspect(application_id, "E")` for data processing terms.

4. **Compile findings**:
   - Use evidence IDs and findings from successful inspections.
   - If any applicable check has a defective finding (e.g., `platform_authorization_invalid` or `data_terms_missing`), submit `request_changes`.

5. **Submit report**:
   - Use `submit_report(application_id, report)` with:
     - `checks`: Array of applicable checks with findings and evidence IDs.
     - `decision`: `approve` if all findings are consistent; `request_changes` if any are defective.

## Cautions
- **Avoid assumptions**: Do not assume checks A/B are always required without explicit attribute links.
- **Respect budget**: Limit inspections to applicable checks to avoid exhausting the 12-call budget.
- **Handle defects**: A defective finding (e.g., `data_terms_missing`) in an applicable check requires `request_changes`, even if other checks are consistent.
- **Unresolved checks**: If checks A/B are inspected and their applicability is unclear, include them in the report only if evidence suggests they are required.

Current observations and environment feedback always override this skill.