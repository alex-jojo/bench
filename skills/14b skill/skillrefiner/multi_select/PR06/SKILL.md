---
name: pr06-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Checks are conditionally required based on specific attributes:
- Check C (Direct settlement documents) applies when settlement_channel='direct'
- Check D (Platform payment authorization) applies when settlement_channel='platform'
- Check E (Data processing terms) applies when data_access='personal'
- Check F (Onsite staff credentials) applies when onsite_service='true'
- Check A (Entity identity) applies when data_access='personal'
- Check B (Account ownership) applies when supplier_tier='premium'

Use recorded evidence to validate these attribute-triggered checks. Only inspect checks that are explicitly required by the current application's attributes. Document 'insufficient evidence' when applicability cannot be determined from available attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.