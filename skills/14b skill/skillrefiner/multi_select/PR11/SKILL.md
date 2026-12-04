---
name: pr11-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence and the following explicit attribute-check mappings:
- Check A (Entity identity): Always applicable when onsite_service=true
- Check B (Account ownership): Always applicable when onsite_service=true
- Check C (Direct settlement documents): Applies when settlement_channel=direct
- Check D (Platform payment authorization): Applies when settlement_channel=platform
- Check E (Data processing terms): Applies when data_access≠none
- Check F (Onsite staff credentials): Applies when onsite_service=true

## Procedure

1. Verify attribute values from the application profile
2. Apply checks based on the above mappings
3. Use inspect() for each applicable check
4. Submit report with findings and evidence IDs
