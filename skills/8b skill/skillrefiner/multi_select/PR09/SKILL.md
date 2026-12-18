---
name: pr09-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Always applicable. Verify applicant's name matches credential name.

### Check B (Account ownership)
Applicable if supplier_tier is 'premium'. Compare account owner's entity ID with applicant's.

### Check C (Direct settlement documents)
Applicable if settlement_channel is 'direct' and data_access is not 'none'.

### Check D (Platform payment authorization)
Applicable if settlement_channel is 'platform' and settlement_region is 'domestic'.

### Check E (Data processing terms)
Applicable if data_access is 'personal'.

### Check F (Onsite staff credentials)
Applicable if onsite_service is 'true'.

## Procedure

1. Inspect checks based on the above conditions in any order.
2. Submit findings for all applicable checks.
3. Use `request_changes` if any applicable finding is defective; otherwise, approve.

## Key observations
- Check B's applicability is tied to supplier_tier='premium' (PR09/R10, PR09/R20).
- Check C requires settlement_channel='direct' and data_access≠'none' (PR09/R02, PR09/R14).
- Check D requires settlement_channel='platform' and settlement_region='domestic' (PR09/R11, PR09/R14).
- Check E depends on data_access='personal' (PR09/R01, PR09/R12).
- Check F depends on onsite_service='true' (PR09/R03, PR09/R11).

