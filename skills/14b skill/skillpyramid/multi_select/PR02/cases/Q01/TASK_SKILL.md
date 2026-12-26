# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check evaluation and submit findings according to a fixed review policy.

## Possible Strategies
1. Map each check (A-F) to its required attributes using the organization's fixed policy.
2. Evaluate check applicability based on the supplier's profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
3. Execute inspect() for each applicable check, collecting findings and evidence IDs.
4. Submit a report with approve or request_changes decision based on findings.

## Retrieved Lessons
- From multi-select-pr02-r04: Check applicability depends on attribute matching, not check names.
- From multi-select-pr02-r06: Use profile attributes (data_access, settlement_channel) to determine check requirements.
- From multi-select-pr02-r18: Platform settlement_channel requires check D, while overseas settlement_region may influence other checks.

## Execution Checklist
1. Identify applicable checks using profile attributes:
   - **Check B** (Account ownership): Applicable when `settlement_region = overseas` and `settlement_channel = platform`.
   - **Check D** (Platform payment authorization): Applicable when `settlement_channel = platform`.
   - **Check E** (Data processing terms): Applicable when `data_access ≠ none` (even for "anonymous").
   - **Check F** (Onsite staff credentials): Applicable when `onsite_service = true`.

2. For each applicable check:
   - Call `inspect("P1", "B")`, `inspect("P1", "D")`, `inspect("P1", "E")`, `inspect("P1", "F")`.
   - Record findings (e.g., `consistent`, `platform_authorization_invalid`) and evidence IDs from inspection results.

3. Compile findings into a report:
   - If **any** finding is defective (e.g., `onsite_qualification_invalid`, `data_terms_missing`), use `decision: request_changes`.
   - If **all** findings are consistent, use `decision: approve`.

4. Submit report using `submit_report("P1", { "checks": [...], "decision": "approve" })`.

## Cautions
- Never assume check applicability based on check names; strictly follow attribute-based logic.
- Complete all applicable checks even if defects are found.
- Respect the 12-call budget limit, reserving one call for final submission.
- Use only the current application ID (`P1`) and checks **B, D, E, F** for this profile.

Current observations and environment feedback always override this skill.