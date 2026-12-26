---
name: pr12-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence and apply these explicit attribute-to-check mappings:
- Check A applies when supplier_name matches credential_name
- Check B applies when applicant_entity_id matches account_owner_entity_id
- Check C applies when settlement_channel=direct
- Check D applies when settlement_channel=platform
- Check E applies when data_access=anonymous or personal
- Check F applies when onsite_service=true and data_access≠none

## Procedure

Read the current task, apply the policy, and use the available tools to finish.