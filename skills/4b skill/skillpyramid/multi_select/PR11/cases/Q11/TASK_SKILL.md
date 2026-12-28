# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application to determine applicable checks (A-F) based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. Map checks to attributes using the fixed policy.
2. Inspect applicable checks in any order.
3. Submit a report with findings and decision based on inspection results.

## Retrieved Lessons
- Check A is always required.
- Check B is required when supplier_tier is standard.
- Check C is required when settlement_channel is direct.
- Check E is required when data_access is not none.
- Check F is required when onsite_service is true.

## Execution Checklist
1. Identify applicable checks based on attributes:
   - Check A: Always required
   - Check B: Supplier tier is standard
   - Check C: Settlement channel is direct
   - Check E: Data access is not none
2. For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record finding and evidence_id
3. After inspecting all applicable checks:
   - If any finding is defective (inconsistent), submit with `request_changes`
   - Else, submit with `approve`

## Cautions
- Ensure all applicable checks are inspected even if defects are found.
- Use the provided `inspect` and `submit_report` tools exactly as described.
- Do not assume checks are required based on attribute names; verify conditions explicitly.
- The decision is based on all applicable checks, not just the first defect found.

Current observations and environment feedback always override this skill.