---
name: multi-select-pr06-r16
description: |
  Supplier application review with mandatory entity and ownership checks
---

# Supplier Application Review

## Purpose
Conduct mandatory entity identity and account ownership checks for all supplier applications, then inspect conditional checks based on application attributes.

## When to Use
- For all supplier application reviews
- When verifying supplier credentials and account ownership
- Before evaluating conditional checks (C-F)

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Applicant entity ID (applicant_entity_id)
- Account owner entity ID (account_owner_entity_id)
- Settlement channel (settlement_channel)
- Onsite service status (onsite_service)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. [reuse skill: check-b-account-ownership | when: always | provides: account ownership verification]
3. If checks A and B are consistent:
   - Inspect Check D (Platform Payment Authorization) if `settlement_channel == "platform"`
   - Inspect Check F (Onsite Staff Credentials) if `onsite_service == true`
4. Submit report with findings from all applicable checks
5. Decision: 
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any finding is defective

## Verification
- Confirm Check A: applicant_name matches credential_name
- Confirm Check B: applicant_entity_id matches account_owner_entity_id
- Validate conditional checks (D/F) based on attribute values
- All checks must pass for approval

## Constraints / Guardrails
- Always inspect checks A and B first
- Conditional checks (D/F) depend on specific attributes
- Cannot skip mandatory checks
- Budget: Use 12 tool calls, prioritizing mandatory checks first

## Output
- Findings from Check A, B, and any applicable conditional checks
- "approve" if all checks are consistent
- "request_changes" if any check has a defect
