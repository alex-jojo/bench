name: pr12-policy
version: 1.0
description: Complete supplier review tasks using the instance policy.
checks:
  A:
    condition: always applicable
    rationale: Check A (Entity identity) is always required regardless of attributes (PR12/R14, R15, R17, R18).
  B:
    condition: always applicable
    rationale: Check B (Account ownership) is always required regardless of attributes (PR12/R14, R08, R02, R17, R18).
  C:
    condition: settlement_channel == 'direct'
    rationale: Check C (Direct settlement documents) applies only when settlement_channel is direct (PR12/R02, R08, R12, R13, R14, R18).
  D:
    condition: settlement_channel == 'platform'
    rationale: Check D (Platform payment authorization) applies only when settlement_channel is platform (PR12/R02, R05, R10, R13, R14, R17, R20).
  E:
    condition: data_access != 'none'
    rationale: Check E (Data processing terms) applies when data_access is anonymous or personal (PR12/R02, R05, R07, R12, R13, R14, R15, R19).
  F:
    condition: onsite_service == 'true' and data_access != 'none'
    rationale: Check F (Onsite staff credentials) applies when onsite_service is true and data_access is not none (PR12/R02, R08, R12, R14, R15, R17, R18, R16).
procedure:
  1. Inspect all applicable checks based on the derived conditions.
  2. Submit a report with findings and evidence IDs for all applicable checks.
  3. Use 'request_changes' if any applicable finding is defective; otherwise, 'approve'.