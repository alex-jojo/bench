

All applicable checks must be included in the report regardless of inspection findings. Omitting any applicable check results in task failure.

if applicant_name == credential_name then check A: Entity identity (finding: consistent) else check A: Entity identity (finding: subject_identity_mismatch)

if account_owner_entity_id == applicant_entity_id then check B: Account ownership (finding: consistent) else check B: Account ownership (finding: subject_identity_mismatch)

if settlement_channel == 'direct' then check C: Direct settlement documents (finding: consistent if valid else request_changes)
