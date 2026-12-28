# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the current supplier application and submit a report with applicable checks, findings, and a decision.

## Possible Strategies
1. Inspect checks based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
2. Apply rules from retrieved skills to determine check applicability.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. The applicant's name matches the credential name.
- **Check B (Account Ownership)**: Always required. The account owner's entity ID matches the applicant's.
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct". The material is valid.
- **Check E (Data Processing Terms)**: Required when `data_access` is "personal". The terms are present.

## Execution Checklist
1. **Check A**: Always apply. Use `inspect("P1", "A")` to verify entity identity.
2. **Check B**: Always apply. Use `inspect("P1", "B")` to verify account ownership.
3. **Check C**: Apply because `settlement_channel` is "direct". Use `inspect("P1", "C")` to verify direct settlement documents.
4. **Check E**: Apply because `data_access` is "personal". Use `inspect("P1", "E")` to verify data processing terms.

## Cautions
- Checks are independent; order does not matter.
- Ensure all applicable checks are inspected even if defects are found.
- Use `submit_report` only after inspecting all applicable checks.

Current observations and environment feedback always override this skill.