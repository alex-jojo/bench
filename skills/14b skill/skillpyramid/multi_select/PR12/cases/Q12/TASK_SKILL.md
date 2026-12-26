# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and approval decision based on profile attributes and material evidence

## Possible Strategies
1. Identify applicable checks using profile attributes
2. Execute inspect calls for each applicable check
3. Compile findings and evidence from inspections
4. Determine approval decision based on findings

## Retrieved Lessons
- **multi-select-pr12-r07**: Check E applies when data_access is personal/anonymous, Check A/B may be always required
- **multi-select-pr12-r10**: Check A is always required, Check D applies when settlement_channel=platform, Check F applies when onsite_service=true
- **multi-select-pr12-r18**: Check E applies when data_access=personal, Check D applies when settlement_channel=platform, Check A applies when supplier_tier=standard

## Execution Checklist
1. **Identify applicable checks**:
   - **Check A (Entity identity)**: Always required (per R10)
   - **Check B (Account ownership)**: Always required (per R04/R10)
   - **Check D (Platform payment authorization)**: Required when settlement_channel=platform (current profile: platform)
   - **Check F (Onsite staff credentials)**: Required when onsite_service=true (current profile: true)
   - **Check E (Data processing terms)**: Not applicable (data_access=none)
   - **Check C (Direct settlement documents)**: Not applicable (settlement_channel=platform)

2. **Execute inspections**:
   - Call `inspect(P1, A)` to verify entity identity
   - Call `inspect(P1, B)` to verify account ownership
   - Call `inspect(P1, D)` to verify platform payment authorization
   - Call `inspect(P1, F)` to verify onsite staff credentials

3. **Compile findings**:
   - Use returned `finding` and `evidence_id` from each inspection
   - Check for any defective findings (e.g., "subject_identity_mismatch", "platform_authorization_invalid", "onsite_qualification_invalid")

4. **Decision logic**:
   - If any applicable check has a defective finding → `request_changes`
   - If all applicable checks are consistent → `approve`

## Cautions
- Do not assume check applicability based on check names alone
- Verify material evidence consistency even if check appears inapplicable
- Always complete all applicable checks regardless of early defects
- Data_access=none may exclude Check E (data processing terms)
- settlement_channel=platform triggers Check D, not Check C
- onsite_service=true triggers Check F regardless of supplier_tier

Current observations and environment feedback always override this skill.