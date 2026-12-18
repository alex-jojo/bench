name: pr11-policy
description: Complete supplier review tasks using the instance policy.

## Applicability rules

### Check A (Entity identity)
Always required. No attribute dependency.

### Check B (Account ownership)
Always required. No attribute dependency.

### Check C (Direct settlement documents)
Applies when settlement_channel is direct.

### Check D (Platform payment authorization)
Applies when settlement_channel is platform.

### Check E (Data processing terms)
Applies when data_access is not 'none' (i.e., anonymous or personal).

### Check F (Onsite staff credentials)
Applies when onsite_service is true.

## Procedure

1. Inspect checks based on the above conditions.
2. Submit findings and decision after inspecting all applicable checks.
3. Use submit_report with findings and evidence IDs from inspections.

