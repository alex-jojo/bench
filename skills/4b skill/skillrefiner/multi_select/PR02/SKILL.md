name: pr02-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules
Use the instance's recorded evidence and strictly adhere to public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) for check applicability.

## Procedure
Read the current task, apply the policy, and use the available tools to finish. Inspect checks based on attribute conditions, complete all applicable checks regardless of defects, and submit reports with findings and evidence IDs. All checks must depend on at most two of the five public attributes.

### Check applicability mapping
- Check A: data_access is 'personal'
- Check B: supplier_tier is 'standard'
- Check C: settlement_channel is 'direct'
- Check D: settlement_channel is 'platform'
- Check E: data_access is 'personal' and supplier_tier is 'premium'
- Check F: onsite_service is 'true'