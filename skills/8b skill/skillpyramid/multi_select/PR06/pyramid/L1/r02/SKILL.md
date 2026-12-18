---
name: multi-select-pr06-r02
description: |
  Supplier Application Check Applicability Rules with Reused Shared Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are required for supplier applications based on attribute values and mandatory identity/ownership verification.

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
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. If Check A has a defect, request changes before proceeding
3. Inspect Check D (Platform payment authorization) when settlement_channel is "platform"
4. Inspect Check F (Onsite staff credentials) when onsite_service is true
5. Inspect Check C (Direct settlement documents) when settlement_channel is "direct"
6. Inspect Check E (Data processing terms) when data_access is "anonymous" or "personal"
7. Submit report with all applicable checks and findings

## Verification
- Confirm check-a-entity-identity completes successfully
- Validate conditional checks match attribute values
- Ensure all required checks are inspected before submission

## Constraints / Guardrails
- Entity identity verification must complete before other checks
- Cannot skip mandatory identity verification
- Conditional checks only execute when attribute conditions are met

## Output
- Findings from all applicable checks
- "approve" if all required checks are consistent
- "request_changes" if any mandatory check has a defect
