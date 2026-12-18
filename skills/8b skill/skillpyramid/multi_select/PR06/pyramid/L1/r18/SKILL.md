---
name: multi-select-pr06-r18
description: |
  Supplier Application Check Applicability Rules with Reused Entity Identity Check
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are required for supplier applications using a reusable entity identity verification check.

## When to Use
- For all supplier application reviews
- When evaluating check applicability based on application attributes

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Applicant entity ID (applicant_entity_id)
- Account owner entity ID (account_owner_entity_id)
- Settlement channel (settlement_channel)
- Data access level (data_access)
- Onsite service status (onsite_service)
- Supplier tier (supplier_tier)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. [reuse skill: check-b-account-ownership | when: always | provides: account ownership verification]
3. If `settlement_channel` is **direct**, inspect **Check C (Direct Settlement Documents)**
4. If `settlement_channel` is **platform**, inspect **Check D (Platform Payment Authorization)**
5. If `data_access` is **personal**, inspect **Check E (Data Processing Terms)**
6. If `onsite_service` is **true**, inspect **Check F (Onsite Staff Credentials)**
7. Submit report with all applicable checks and findings

## Verification
- Confirm entity identity verification (Check A) passes with "consistent" finding
- Validate account ownership verification (Check B) passes with "consistent" finding
- Validate conditional checks (C-F) align with attribute values
- Ensure all required checks are inspected before submission

## Constraints / Guardrails
- Always inspect entity identity check (A) and account ownership check (B) first
- Conditional checks (C-F) depend on specific attributes
- Cannot skip entity identity or account ownership checks under any circumstances
- Must use exact check IDs and evidence IDs from inspections

## Output
- Findings from all applicable checks
- "approve" if all required checks pass
- "request_changes" if any applicable check has a defect
