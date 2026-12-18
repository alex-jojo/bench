# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute dependencies and submitting a compliant report with findings and evidence IDs.

## Possible Strategies
1. Always perform entity verification checks (A and B) first
2. Inspect platform payment authorization (D) due to platform settlement channel
3. Verify onsite staff credentials (F) due to onsite service requirement
4. Skip data processing terms (E) since data access is anonymous
5. Skip direct settlement documents (C) since settlement channel is platform

## Retrieved Lessons
- Entity verification checks (A/B) are always required
- Platform payment authorization (D) is required for platform settlements
- Onsite staff credentials (F) are required for onsite services
- Data processing terms (E) only apply to personal data access
- Direct settlement documents (C) only apply to direct payment channels

## Execution Checklist
1. Call `inspect("P1", "A")` to verify entity identity
2. Call `inspect("P1", "B")` to verify account ownership
3. Call `inspect("P1", "D")` for platform payment authorization
4. Call `inspect("P1", "F")` for onsite staff credentials
5. Collect findings and evidence IDs from all inspections
6. Call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Entity verification checks must be completed before other inspections
- Platform payment authorization is required for overseas platform settlements
- Onsite staff credentials must be verified for true onsite service
- Always use the correct material handles (M1-M6) for evidence IDs
- Reserve one call for submission to handle unexpected defects

Current observations and environment feedback always override this skill.