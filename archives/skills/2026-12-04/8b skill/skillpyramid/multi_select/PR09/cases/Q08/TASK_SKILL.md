# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks using attribute-based applicability rules and submit findings with evidence IDs. The task class is Supplier Application Review, with the intended outcome of completing all applicable checks and submitting a decision.

## Possible Strategies
1. Identify applicable checks based on (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Inspect checks in parallel to conserve budget
3. Submit report after all inspections using the final call

## Retrieved Lessons
- Use check A (entity identity) for credential verification (multi-select-pr09-r11)
- Use check D (platform authorization) for platform settlements (multi-select-pr09-r07)
- Use check E (data terms) for personal data access (multi-select-pr09-r04)
- Always inspect check B (account ownership) (multi-select-pr09-r04)

## Execution Checklist
1. **Check A (Entity Identity)** - Always required. Verify applicant name matches credential.
   - Call: inspect("P1", "A")
   - Evidence: M1

2. **Check B (Account Ownership)** - Always required. Verify entity ID match.
   - Call: inspect("P1", "B")
   - Evidence: M2

3. **Check D (Platform Authorization)** - Required due to platform channel and overseas region. Verify authorizing entity and signature.
   - Call: inspect("P1", "D")
   - Evidence: M4

4. **Check E (Data Terms)** - Required due to personal data access. Confirm purpose limitations, access controls, and deletion terms.
   - Call: inspect("P1", "E")
   - Evidence: M5

5. **Submit Report** - Final call to submit findings. Use request_changes if any check has defective findings.
   - Call: submit_report("P1", {checks: [...], decision: "approve/request_changes"})
   - Evidence: M1/M2/M4/M5

## Cautions
- Check A and B must always be inspected even if other checks fail
- Platform settlements (platform channel + overseas region) require Check D
- Personal data access requires Check E
- Reserve final call for submit_report to ensure all inspections complete
- Material defects in any check require request_changes regardless of other findings

Current observations and environment feedback always override this skill.