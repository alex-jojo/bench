# Supplier Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application profile attributes to determine which of the six checks (A-F) are applicable based on the fixed review policy.

## Possible Strategies
1. Inspect each check against the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Apply checks based on attribute combinations defined by the policy (at most two attributes per check).
3. Submit a report with findings and evidence IDs for all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required regardless of attributes (evidence from trajectory R14).
- **Check B (Account Ownership)**: Required if `onsite_service` is true and `supplier_tier` is standard (evidence from trajectory R01).
- **Check C (Direct Settlement Documents)**: Required if `settlement_channel` is direct (evidence from trajectory R14).
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service` is true (evidence from trajectory R15).

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity (applicant name vs. credential).
2. **Check B**: Required if `onsite_service` is true and `supplier_tier` is standard. Inspect account ownership.
3. **Check C**: Required if `settlement_channel` is direct. Inspect direct settlement documents.
4. **Check F**: Required if `onsite_service` is true. Inspect onsite staff credentials.

## Cautions
- **Check D (Platform Payment Authorization)**: Not required if `settlement_channel` is direct.
- **Check E (Data Processing Terms)**: Not required if `data_access` is none.
- **Uninspected checks**: Only include in report if explicitly applicable based on attributes.

Current observations and environment feedback always override this skill.