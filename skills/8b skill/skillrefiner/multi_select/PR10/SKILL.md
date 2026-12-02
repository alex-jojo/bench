name: pr10-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

1. **Mandatory checks**: Always inspect checks A (Entity identity) and B (Account ownership) regardless of attributes.
2. **Conditional checks**: 
   - Check C (Direct settlement documents) applies when settlement_channel='direct'
   - Check D (Platform payment authorization) applies when settlement_channel='platform'
   - Check E (Data processing terms) applies only if data_access='personal'
   - Check F (Onsite staff credentials) applies when onsite_service='true'
3. **Attribute dependencies**: 
   - Check A applies when data_access ≠ 'none'
   - Check B applies when supplier_tier='premium'

## Procedure

Read the current task, apply the policy, and use the available tools to finish. Verify all attribute conditions explicitly before inspecting any check. Complete all required checks before submission. If applicability cannot be determined with current data, flag as unresolved and do not consume tool calls.

## Guardrails

- Never inspect checks without verifying their attribute conditions
- Complete all required checks before submitting
- Do not assume applicability for checks with unresolved conditions