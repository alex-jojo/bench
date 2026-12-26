---
name: pr09-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
- **Applies when**: settlement_region is overseas and settlement_channel is platform (evidenced in PR09/R13). No clear attribute dependency for other cases.
- **Unresolved**: Applicability when data_access is none (PR09/R03) conflicts with other cases.

### Check B (Account ownership)
- **Applies when**: settlement_channel is platform (evidenced in PR09/R07, R11, R17) or supplier_tier is premium (PR09/R02). No consistent attribute linkage.
- **Unresolved**: Dependency on data_access or supplier_tier remains untested.

### Check C (Direct settlement documents)
- **Applies when**: settlement_channel is direct (evidenced in PR09/R09, R10, R20). Inapplicable when settlement_channel is platform (PR09/R11, R12).

### Check D (Platform payment authorization)
- **Applies when**: settlement_channel is platform AND data_access is personal (evidenced in PR09/R17). Inapplicable when data_access is none (PR09/R19).
- **Unresolved**: Conflicting outcomes in PR09/R11 (reward 0 with platform channel).

### Check E (Data processing terms)
- **Applies when**: data_access is personal (evidenced in PR09/R01, R14, R18, R20). Inapplicable when data_access is none (PR09/R07, R11, R16).

### Check F (Onsite staff credentials)
- **Applies when**: onsite_service is true (evidenced in PR09/R05, R09, R10, R15, R18). Inapplicable when onsite_service is false (PR09/R02, R12, R16).

## Procedure
1. Use `inspect` for each check based on derived conditions.
2. Submit report with findings and evidence IDs.
3. Use `request_changes` if any applicable check has a defective finding.
