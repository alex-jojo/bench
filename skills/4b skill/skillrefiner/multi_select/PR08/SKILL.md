---
name: pr08-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules
- **Check A (Entity identity)**: Always required. 
- **Check B (Account ownership)**: Always required. 
- **Check C (Direct settlement documents)**: Applies when `settlement_channel` is 'direct'. 
- **Check D (Platform payment authorization)**: Applies when `settlement_channel` is 'platform'. 
- **Check E (Data processing terms)**: Applies when `data_access` is not 'none' (i.e., 'personal' or 'anonymous'). 
- **Check F (Onsite staff credentials)**: Applies when `onsite_service` is 'true' and `supplier_tier` is not 'standard'.

## Procedure
Use the instance's recorded evidence. Inspect checks based on the conditions above. Submit a report with findings and decisions after inspecting all applicable checks.

## Key Observations
- **PR08/R08**: Check F excluded when `supplier_tier` is 'standard' and `onsite_service` is 'true'.
- **PR08/R10**: Check F applied when `onsite_service` is 'true' and `supplier_tier` is 'premium'.
- **PR08/R01**: Check C applied when `settlement_channel` is 'direct'.
- **PR08/R05**: Check E applied when `data_access` is 'personal'.
- **PR08/R19**: Check F applied when `onsite_service` is 'true' and `supplier_tier` is 'premium'.

## Notes
- Conflicts resolved by prioritizing `supplier_tier` for Check F. 
- Check A/B are always required regardless of attributes. 
- Check C/D are tied to `settlement_channel`. 
- Check E depends on `data_access` not being 'none'.