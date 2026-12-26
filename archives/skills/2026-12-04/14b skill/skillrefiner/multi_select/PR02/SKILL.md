<full revised skill, placeholders intact>
---
name: pr02-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence. Apply checks based on explicit attribute conditions:
- Check A (Entity identity) and Check B (Account ownership) are always required
- Check C (Direct settlement documents) applies when settlement_channel=direct
- Check D (Platform payment authorization) applies when settlement_channel=platform
- Check E (Data processing terms) applies when data_access=personal
- Check F (Onsite staff credentials) applies when onsite_service=true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.