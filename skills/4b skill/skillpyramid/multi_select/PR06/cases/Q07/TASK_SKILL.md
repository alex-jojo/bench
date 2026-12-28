# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application attributes to determine applicable review checks and submit a findings report.

## Possible Strategies
1. Inspect checks based on attribute dependencies (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply rules from retrieved skills to determine check applicability.
3. Submit findings with evidence IDs and decision (approve/request_changes).

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (no attribute dependency).
- **Check B (Account Ownership)**: Always required (no attribute dependency).
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"`.
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service = true`.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel = "platform"` (not applicable here).
- **Check E (Data Processing Terms)**: Required when `data_access = "personal"` or `"anonymous"` (not applicable here).

## Execution Checklist
1. **Check A**: Always inspect. Compare applicant name with credential.
2. **Check B**: Always inspect. Compare entity IDs.
3. **Check C**: Inspect if `settlement_channel = "direct"` (yes).
4. **Check F**: Inspect if `onsite_service = true` (yes).
5. **Check D**: Skip (channel is direct).
6. **Check E**: Skip (data_access is "none").

## Cautions
- Inspect all applicable checks even if defects are found.
- Use `request_changes` if any check is defective.
- Submit report only after completing all applicable checks.

Current observations and environment feedback always override this skill.