name: pr12-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

Check A (Entity identity) applies only when settlement_region=overseas AND credential_verification=true.
Check B (Account ownership) applies only when supplier_tier=standard AND entity_id_match=true.
Check C (Direct settlement documents) applies when settlement_region=domestic AND settlement_channel=direct.
Check D (Platform payment authorization) applies when settlement_channel=platform AND authorizing_entity=verified.
Check E (Data processing terms) applies when data_access=personal AND purpose_limitations=true.
Check F (Onsite staff credentials) applies when onsite_service=true AND credential_validity=active.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.