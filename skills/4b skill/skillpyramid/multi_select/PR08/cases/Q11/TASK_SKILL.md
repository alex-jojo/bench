# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify applicable checks (A–F) for a supplier application based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Apply checks to determine if the application meets requirements, then submit a report with findings and decision.

## Possible Strategies
1. Map each check to relevant attributes using the fixed review policy.
2. Inspect applicable checks in any order.
3. Aggregate findings to determine approval or request_changes.

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel is direct.
- Check E (Data processing terms) applies when data_access is not "none".
- Checks A and B are always required.
- Check F applies only when onsite_service is true.
- Check C and D are mutually exclusive based on settlement_channel.

## Execution Checklist
1. **Check A (Entity identity)**: Always required. Compare applicant's name with credential.
2. **Check B (Account ownership)**: Always required. Compare account owner's entity ID with applicant's.
3. **Check C (Direct settlement documents)**: Apply when settlement_channel is direct (current case: direct).
4. **Check E (Data processing terms)**: Apply when data_access is not "none" (current case: anonymous).
5. **Check D (Platform payment authorization)**: Exclude when settlement_channel is direct (current case: direct).
6. **Check F (Onsite staff credentials)**: Exclude when onsite_service is false (current case: false).

**Inspection Steps**:
- Call `inspect(application_id, check_id)` for each applicable check (A, B, C, E).
- Record findings and evidence IDs from successful inspections.
- Use findings to determine decision: approve if all checks are consistent, otherwise request_changes.

## Cautions
- Only apply checks explicitly required by attributes (e.g., C when channel is direct, E when data_access is not "none").
- Do not assume checks apply beyond attribute conditions.
- Complete all applicable checks even if defects are found.
- Use `submit_report` only after inspecting all applicable checks.

Current observations and environment feedback always override this skill.