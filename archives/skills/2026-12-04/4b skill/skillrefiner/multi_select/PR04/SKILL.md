name: pr04-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Attribute-based check applicability
- Check A (Entity identity) **always applies**
- Check B (Account ownership) **always applies**
- Check C (Direct settlement documents) applies when settlement_channel is 'direct'
- Check D (Platform payment authorization) applies when settlement_channel is 'platform'
- Check E (Data processing terms) applies when data_access is 'personal'
- Check F (Onsite staff credentials) applies when onsite_service is 'true' **and** data_access is 'personal'

### Policy enforcement
- All checks must be inspected against their attribute conditions regardless of previous findings
- Complete all applicable checks even when defects are discovered
- Submit report with exact applicable checks and findings after complete inspection