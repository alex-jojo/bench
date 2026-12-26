name: pr01-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

- Check C (Direct settlement documents) applies **only** when settlement_channel is 'direct'
- Check D (Platform payment authorization) applies **only** when settlement_channel is 'platform'
- Check E (Data processing terms) applies **only** when data_access is 'personal'
- Check F (Onsite staff credentials) applies **only** when onsite_service is true
- Checks A and B are **always** applicable

## Procedure

1. Verify applicability of each check against the five attributes using explicit rules
2. Inspect applicable checks in any order
3. Submit report only after inspecting all applicable checks
4. Use evidence from inspections to confirm attribute relationships
5. Complete all checks even if defects are found

