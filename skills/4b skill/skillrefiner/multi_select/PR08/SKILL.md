pr08-policy
---
name: pr08-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review
## Applicability rules
Checks are applied based on fixed policy and public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) as defined in the task.
## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Applicability conditions
- Check A (Entity identity): Always required
- Check B (Account ownership): Always required
- Check C (Direct settlement documents): Required when settlement_channel=direct
- Check D (Platform payment authorization): Required when settlement_channel=platform
- Check E (Data processing terms): Required when data_access=personal
- Check F (Onsite staff credentials): Required when onsite_service=true