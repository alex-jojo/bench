# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Inspect each check (A–F) based on the five public attributes.
2. Apply checks based on the following rules:
   - Check A: Always required.
   - Check B: Always required.
   - Check C: Required when settlement_channel = direct.
   - Check D: Required when settlement_channel = platform.
   - Check E: Required when data_access = personal.
   - Check F: Required when onsite_service = true.
3. Submit a report with findings and decision.

## Retrieved Lessons
- Check A is always required (multi-select-pr04-r16, multi-select-pr04-r19).
- Check B is always required (multi-select-pr04-r16, multi-select-pr04-r19).
- Check D is required when settlement_channel = platform (multi-select-pr04-r16, multi-select-pr04-r19).
- Check E is required when data_access = personal (multi-select-pr04-r16, multi-select-pr04-r19).
- Check F is required when onsite_service = true (multi-select-pr04-r16, multi-select-pr04-r19).

## Execution Checklist
1. **Check A (Entity Identity)**: Always required. Inspect to verify applicant name matches credential.
2. **Check B (Account Ownership)**: Always required. Inspect to verify account owner's entity ID matches applicant's.
3. **Check D (Platform Payment Authorization)**: Required when settlement_channel = platform. Inspect to verify platform authorization and signature verification.
4. **Check E (Data Processing Terms)**: Required when data_access = personal. Inspect to verify presence of purpose limitations, access controls, and deletion terms.
5. **Check F (Onsite Staff Credentials)**: Required when onsite_service = true. Inspect to verify staff member's employer and credential validity.

## Cautions
- Ensure checks are based on exactly two attributes.
- Avoid assumptions about checks not explicitly tied to the five attributes.
- Complete all applicable checks even if a material defect is found.
- Use `request_changes` if any finding is defective; otherwise, use `approve`.