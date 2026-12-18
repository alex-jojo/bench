name: pr07-policy
version: 1.0
description: Complete supplier review tasks using the instance policy.
checks:
  A:
    condition: always applicable
    action: inspect(application_id, 'A')
    finding: defective if applicant_name != credential_name
  B:
    condition: always applicable
    action: inspect(application_id, 'B')
    finding: defective if applicant_entity_id != account_owner_entity_id
  C:
    condition: settlement_channel == 'direct'
    action: inspect(application_id, 'C')
    finding: defective if document_number or issuer_verification invalid
  D:
    condition: settlement_channel == 'platform'
    action: inspect(application_id, 'D')
    finding: defective if authorizing_entity invalid
  E:
    condition: data_access in ['anonymous', 'personal']
    action: inspect(application_id, 'E')
    finding: defective if purpose_limitations, access_controls, or deletion_terms missing
  F:
    condition: onsite_service == 'true'
    action: inspect(application_id, 'F')
    finding: defective if employer_entity_id != applicant_entity_id or credential_invalid
actions:
  submit_report:
    condition: all applicable checks inspected
    decision: approve if no defective findings, else request_changes
