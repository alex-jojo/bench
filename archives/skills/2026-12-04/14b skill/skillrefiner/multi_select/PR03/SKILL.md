---
name: pr03-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence and apply attribute-specific check mappings:
- **Check A (Entity identity)** applies always
- **Check B (Account ownership)** applies when settlement_channel is 'platform' or data_access is 'none'
- **Check C (Direct settlement documents)** applies only when settlement_channel is 'direct'
- **Check D (Platform payment authorization)** applies only when settlement_channel is 'platform'
- **Check E (Data processing terms)** applies when data_access is 'anonymous' or 'personal'
- **Check F (Onsite staff credentials)** applies only when onsite_service is 'true'

## Procedure

1. Always inspect checks A and B first
2. Conditionally apply checks C-F based on attribute values in the application
3. Inspect all applicable checks even with unresolved attributes
4. Use material defects in findings to justify request_changes decisions
5. Submit report with exact set of applicable checks and their findings