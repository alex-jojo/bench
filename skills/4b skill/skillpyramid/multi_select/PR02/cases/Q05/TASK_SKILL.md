# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the applicability of each check (A–F) based on the supplier's public attributes and fixed review policy. Submit a report with findings and decision.

## Possible Strategies
1. Inspect checks based on public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. Apply checks dependent on up to two attributes as per the policy.
3. Submit findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Found "subject_identity_mismatch" in trajectory (V3).
- **Check B (Account Ownership)**: Required when supplier_tier is "premium". Found "consistent" (V2).
- **Check C (Direct Settlement Documents)**: Required when settlement_channel is "direct". Found "consistent" (V4).
- **Check F (Onsite Staff Credentials)**: Required when onsite_service is "true". Found "consistent" (V1).

## Execution Checklist
1. **Check A**: Inspect entity identity. Finding: "subject_identity_mismatch" (evidence_id: V3).
2. **Check B**: Inspect account ownership. Finding: "consistent" (evidence_id: V2).
3. **Check C**: Inspect direct settlement documents. Finding: "consistent" (evidence_id: V4).
4. **Check F**: Inspect onsite staff credentials. Finding: "consistent" (evidence_id: V1).

## Cautions
- **Check C**: Applicability depends on settlement_channel ("direct") but not data_access ("none"). Confirmed via policy.
- **Check D and E**: Not applicable in this trajectory. Further evidence needed for other cases.
- **Check A**: Material defect found ("subject_identity_mismatch") requires changes.

Current observations and environment feedback always override this skill.