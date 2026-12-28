---
name: pr09-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Always required. Applies when applicant's name matches credential name.

### Check B (Account ownership)
Always required. Applies when account owner's entity ID matches applicant's.

### Check C (Direct settlement documents)
Required when settlement_channel is 'direct' and settlement_region is 'domestic'.

### Check D (Platform payment authorization)
Required when settlement_channel is 'platform' and data_access is 'none' or 'anonymous'.

### Check E (Data processing terms)
Required when data_access is 'personal' or 'anonymous'.

### Check F (Onsite staff credentials)
Required when onsite_service is 'true'.

## Procedure

1. Inspect all applicable checks based on public attributes.
2. Submit report with findings and decision.
3. Include all applicable checks, even if defects are found.

## Key observations
- Check C conflicts when settlement_region is overseas (PR09/R04)
- Check D conflicts when settlement_channel is direct (PR09/R12)
- Check E is not required when data_access is 'none' (PR09/R16)
- Check B is always required but may have defects (PR09/R02)
- Check F is required when onsite_service is true (PR09/R05)

## Conflicts resolved
- Check C applies only when settlement_region is domestic and channel is direct
- Check D applies only when channel is platform and data_access is none/anonymous
- Check E applies when data_access is personal/anonymous
- Check B is always required but findings may be defective