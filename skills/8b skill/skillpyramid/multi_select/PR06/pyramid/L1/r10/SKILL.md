---
name: multi-select-pr06-r10
description: |
  Supplier application review with mandatory identity and ownership checks
---

# Supplier Application Review (R10)

## Purpose
Conduct supplier application review with mandatory entity identity and account ownership checks, followed by conditional settlement verification.

## When to Use
- For supplier applications with settlement_channel: direct and settlement_region: domestic
- After verifying check-a-entity-identity and check-b-account-ownership

## Inputs / Expected Context
- Applicant name (applicant_name)
- Credential name (credential_name)
- Applicant entity ID (applicant_entity_id)
- Account owner entity ID (account_owner_entity_id)
- Settlement channel (settlement_channel)
- Settlement region (settlement_region)

## Workflow
1. [reuse skill: check-a-entity-identity | when: mandatory | provides: identity verification]
2. [reuse skill: check-b-account-ownership | when: mandatory | provides: ownership verification]
3. If settlement_channel is "direct" and settlement_region is "domestic":
   - Inspect **Check C (Direct Settlement Documents)**  
     - Verify document number, issuer verification, and validity on application date
4. Submit report with findings from A/B/C and decision

## Verification
- Check-a-entity-identity and check-b-account-ownership must pass for approval
- Check C must validate documents for direct domestic payments
- All findings must be consistent for "approve" decision

## Constraints / Guardrails
- Must inspect check-a-entity-identity and check-b-account-ownership first
- Check C only applies to direct domestic settlements
- Cannot skip mandatory identity or ownership verification

## Output
- Findings from check-a-entity-identity, check-b-account-ownership, and Check C
- "approve" if all mandatory checks pass
- "request_changes" if any check has a defect
