---
name: pr12-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A: Entity identity
- Always applicable (reward 1 in PR12/R15 step 3). Inspect regardless of attributes.

### Check B: Account ownership
- Always required (reward 1 in PR12/R14 step 1). Inspect regardless of attributes.

### Check C: Direct settlement documents
- Applicable when settlement_channel is direct (PR12/R02 step 2, PR12/R13 step 1).

### Check D: Platform payment authorization
- Applicable when settlement_channel is platform (PR12/R01 step 2, PR12/R14 step 1).

### Check E: Data processing terms
- Applicable when data_access is anonymous or personal (PR12/R02 step 3, PR12/R14 step 2).

### Check F: Onsite staff credentials
- Applicable when onsite_service is true AND data_access is not none (PR12/R14 step 4, PR12/R16 step 1).

## Procedure

1. **Inspect all applicable checks** based on the above conditions. Use `inspect(application_id, check_id)` for each applicable check.
2. **Submit findings** using `submit_report(application_id, report)` with all applicable checks, their findings, and evidence IDs.
3. **Decision**: Approve if all applicable checks pass; request changes if any defective findings exist.

## Key observations
- **Check B** is always required (PR12/R14 step 1), overriding cluster conflicts.
- **Check F** depends on both `onsite_service` and `data_access` (PR12/R16 step 1).
- **Check E** applies to `anonymous` or `personal` data access (PR12/R02 step 3).
- **Check C** and **D** are mutually exclusive based on `settlement_channel` (PR12/R12 step 1).

Confidence: 0.95