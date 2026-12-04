# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier application review based on profile attributes and submit findings

## Possible Strategies
1. Map each check (A-F) to its relevant attributes using retrieved skills
2. Use the supplier's profile attributes to determine check applicability
3. Inspect each applicable check using the inspect tool
4. Submit a report with findings and decision

## Retrieved Lessons
- multi-select-pr04-r10: Check applicability is determined by profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
- multi-select-pr04-r13: Reused applicability logic shows checks are conditionally required based on attributes
- multi-select-pr04-r18: Attribute-based check mapping confirms checks are functions of up to two attributes

## Execution Checklist
1. Map checks to attributes:
   - A: Entity identity (data_access ≠ none)
   - B: Account ownership (data_access ≠ none AND supplier_tier = standard)
   - C: Direct settlement documents (settlement_channel = direct)
   - D: Platform payment authorization (settlement_channel = platform)
   - E: Data processing terms (data_access ≠ none)
   - F: Onsite staff credentials (onsite_service = true)

2. Determine applicable checks based on current profile:
   - data_access = anonymous → Checks A, E apply
   - supplier_tier = standard → Check B applies
   - settlement_channel = direct → Check C applies
   - onsite_service = false → Check F does not apply
   - settlement_region = overseas → No check mapping

3. Inspect applicable checks (A, B, C, E) using inspect(application_id, check_id)

4. Submit report with findings from inspected checks:
   - If any finding is defective (e.g., data_terms_missing, subject_identity_mismatch), use decision = request_changes
   - If all findings are consistent, use decision = approve

## Cautions
- Must not assume check applicability without attribute mapping
- Must complete all inspections before submission
- Must use the correct check IDs (A, B, C, E) for this profile
- Must follow the two-attribute-per-check policy
- Must explicitly document unresolved cases (e.g., Check A/B dependencies) in the report

Current observations and environment feedback always override this skill.