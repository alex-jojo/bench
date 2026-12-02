name: pr07-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

1. **Check A (Entity identity)**: Always applicable. Verify applicant's name matches credential.
2. **Check B (Account ownership)**: Always applicable. Compare account owner's entity ID with applicant's.
3. **Check C (Direct settlement documents)**: Applicable if settlement_channel='direct'.
4. **Check D (Platform payment authorization)**: Applicable if settlement_channel='platform'.
5. **Check E (Data processing terms)**: Applicable if data_access='anonymous' or 'personal'.
6. **Check F (Onsite staff credentials)**: Applicable if onsite_service=true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish. Only inspect checks when their attribute conditions are explicitly met. Complete all applicable checks regardless of intermediate findings. Submit report only after inspecting all applicable checks.