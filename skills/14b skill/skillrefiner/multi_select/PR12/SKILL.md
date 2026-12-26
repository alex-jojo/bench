---
name: pr12-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Each check applies based on the following conditions derived from historical observations:

### Check A: Entity identity
- **Always required** regardless of other attributes.

### Check B: Account ownership
- **Applies when** applicant_entity_id matches account_owner_entity_id.

### Check C: Direct settlement documents
- **Applies when** settlement_channel is 'direct'.
- **Excluded when** settlement_channel is 'platform' (e.g., R03, R06).

### Check D: Platform payment authorization
- **Applies when** settlement_channel is 'platform'.

### Check E: Data processing terms
- **Applies when** data_access is 'anonymous' or 'personal'.
- **Excluded when** data_access is 'none' (e.g., R19).

### Check F: Onsite staff credentials
- **Applies when** onsite_service is 'true'.
- **Unresolved exceptions**: In R16 and R18, Check F was inapplicable despite onsite_service being 'true' (possible dependency on supplier_tier or data_access).

## Procedure

1. Use the current application ID.
2. For each check, determine applicability based on the above conditions.
3. Call `inspect` for each applicable check, recording findings and evidence IDs.
4. Submit a report with all applicable checks and their findings. Use `request_changes` if any check has a defective finding.

**Key observations**: Conflicts in Check F's applicability (e.g., R16, R18) suggest unresolved dependencies on supplier_tier or data_access. All other checks align with their defined conditions across historical episodes.