---
name: multi-select-pr06-r13
description: |
  Supplier Application Check Applicability Rules with Shared Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are required for supplier applications using shared entity verification and attribute-based checks.

## When to Use
- For all supplier application reviews
- After verifying entity identity and account ownership

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Applicant entity ID (applicant_entity_id)
- Account owner entity ID (account_owner_entity_id)
- Settlement channel (settlement_channel)
- Data access level (data_access)
- Onsite service status (onsite_service)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity verification]
2. [reuse skill: check-b-account-ownership | when: always | provides: account ownership verification]
3. If `settlement_channel` is "direct", inspect Check C
4. If `settlement_channel` is "platform", inspect Check D
5. If `data_access` is "personal", inspect Check E
6. If `onsite_service` is "true", inspect Check F
7. Confirm all findings are consistent
8. Make final approval decision

## Verification
- Check A: Confirm applicant_name matches credential_name
- Check B: Confirm applicant_entity_id matches account_owner_entity_id
- Check C: Validate document number and issuer verification
- Check D: Verify platform authorization signature
- Check E: Confirm purpose limitations and access controls
- Check F: Validate onsite staff credentials
- All checks must pass for approval

## Constraints / Guardrails
- Always inspect Check A and B first
- Attribute-dependent checks (C-F) must follow entity verification
- Cannot skip mandatory checks
- Must handle all trajectory variations

## Output
- Findings from all inspected checks
- "approve" if all checks are consistent
- "request_changes" if any findings are defective
