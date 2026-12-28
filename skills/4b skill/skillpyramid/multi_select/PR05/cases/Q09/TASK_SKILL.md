# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on applicable checks. Determine if all checks are consistent or if any require changes.

## Possible Strategies
1. Inspect checks based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. Apply rules from retrieved skills to determine check applicability.
3. Submit a report with findings and decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes. Evidence: Applicant name matches credential name.
- **Check B (Account Ownership)**: Always required, regardless of attributes. Evidence: Account owner and applicant entity IDs match.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform". Evidence: Authorization valid.
- **Check E (Data Processing Terms)**: Required when `data_access` is "personal". Evidence: Terms include purpose limitations, access controls, and deletion.

## Execution Checklist
1. **Check A**: Inspect using `inspect("P1", "A")`. Finding: Consistent (evidence: M1).
2. **Check B**: Inspect using `inspect("P1", "B")`. Finding: Consistent (evidence: M2).
3. **Check D**: Inspect using `inspect("P1", "D")`. Finding: Consistent (evidence: M4).
4. **Check E**: Inspect using `inspect("P1", "E")`. Finding: Consistent (evidence: M5).

## Cautions
- Checks not directly tied to attributes (e.g., A, B) are always required.
- Ensure all applicable checks are inspected even if defects are found.
- Use `submit_report` with findings and decision after all checks are complete.

Current observations and environment feedback always override this skill.