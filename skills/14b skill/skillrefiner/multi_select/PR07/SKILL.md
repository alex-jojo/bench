---
name: pr07-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check Conditions
- **Check C (Direct settlement documents)** applies when `settlement_channel = 'direct'` (PR07/R02, R03, R06, R12, R15, R19).
- **Check D (Platform payment authorization)** applies when `settlement_channel = 'platform'` (PR07/R04, R07, R09, R11, R14, R17, R18, R20).
- **Check E (Data processing terms)** applies when `data_access ≠ 'none'` (PR07/R03, R09, R11, R15, R18, R19, R20).
- **Check F (Onsite staff credentials)** applies when `onsite_service = true` (PR07/R07, R12, R15, R16, R19).

### Unresolved Checks
- **Check A (Entity identity)** and **Check B (Account ownership)** have no confirmed attribute-based conditions (PR07/R02, R03, R04, R05, R07, R10, R13, R15, R16, R19, R20). Their applicability appears independent of public attributes like `settlement_region`, `data_access`, or `supplier_tier`.

## Procedure
1. Use the above conditions to determine which checks apply to the current application.
2. Inspect each applicable check using `inspect(application_id, check_id)`.
3. Submit a report with findings, evidence IDs, and a decision (`approve` or `request_changes`) using `submit_report(application_id, report)`.

## Key Observations
- Check C is inapplicable when `settlement_channel ≠ 'direct'` (PR07/R09, R18).
- Check D is inapplicable when `settlement_channel ≠ 'platform'` (PR07/R02, R03, R15).
- Check E is inapplicable when `data_access = 'none'` (PR07/R02, R06, R10).
- Check F is inapplicable when `onsite_service = false` (PR07/R03, R09, R12, R16).
- Checks A and B are sometimes applicable regardless of public attributes (PR07/R02, R04, R05, R07, R10, R13, R15, R16, R19, R20).