---
name: multi-select-pr06-r08
description: |
  Supplier Application Review Rules with Always Applicable Checks
---

# Supplier Application Review Rules

## Purpose
Verify supplier applications using mandatory checks A and B, then inspect conditional checks based on application attributes.

## When to Use
- For all supplier application reviews
- After verifying entity identity and account ownership

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Applicant entity ID (applicant_entity_id)
- Account owner entity ID (account_owner_entity_id)
- Settlement channel (settlement_channel)
- Onsite service status (onsite_service)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. If `settlement_channel == "direct"`:
   - Inspect Check C (Direct Settlement Documents)
3. If `onsite_service == true`:
   - Inspect Check F (Onsite Staff Credentials)
4. Submit report with all applicable findings
5. Decision: "approve" if all applicable checks pass, else "request_changes"

## Verification
- Confirm Check A findings from check-a-entity-identity
- Validate conditional checks (C/F) based on attribute values
- Ensure all required checks are inspected before submission

## Constraints / Guardrails
- Always inspect Check A first
- Conditional checks (C/F) depend on specific attributes
- Cannot skip mandatory checks
- Must use evidence from Check A for approval

## Output
- Findings from Check A and any conditional checks
- "approve" if all applicable checks are consistent
- "request_changes" if any defect is found
