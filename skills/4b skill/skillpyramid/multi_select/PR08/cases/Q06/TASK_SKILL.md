# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify applicable supplier review checks (A–F) based on public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Submit a report with findings and decision.

## Possible Strategies
1. Map checks to their required attributes using predefined rules.
2. Inspect applicable checks in any order.
3. Aggregate findings to determine approval or request_changes.

## Retrieved Lessons
- **Always apply checks A and B** regardless of attributes.
- **Check C and D are mutually exclusive** based on settlement_channel.
- **Check E applies only when data_access is not "none"**.
- **Check F applies only when onsite_service is "true"**.

## Execution Checklist
1. **Check A (Entity identity)**: Always apply. Compare applicant's name with credential.
2. **Check B (Account ownership)**: Always apply. Compare account owner's entity ID with applicant's.
3. **Check D (Platform payment authorization)**: Apply because settlement_channel is "platform".
4. **Check C (Direct settlement documents)**: Not apply (mutually exclusive with D).
5. **Check E (Data processing terms)**: Not apply (data_access is "none").
6. **Check F (Onsite staff credentials)**: Not apply (onsite_service is false).

**Inspect each applicable check**:
- Call `inspect(application_id, check_id)` for A, B, D.
- Record findings and evidence IDs.

**Submit report**:
- Include checks A, B, D.
- Decision: "approve" if all checks are consistent; "request_changes" if any finding is defective.

## Cautions
- Only apply checks based on their attribute conditions.
- Always inspect A and B first.
- If any check returns a defective finding (e.g., "subject_identity_mismatch"), request changes.
- Current observations override skill logic.