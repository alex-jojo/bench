---
name: multi-select-pr09-r04
description: |
  Supplier Application Review Rules with Entity Verification Reuse
---

# Supplier Application Review Rules

## Purpose
Apply review checks to supplier applications using standardized entity verification procedures for mandatory identity and ownership verification, with conditional checks for other requirements.

## When to Use
For supplier applications requiring mandatory entity verification (Checks A/B) and conditional checks based on attributes like settlement_channel, data_access, and onsite_service.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID
- Settlement details (channel, region)
- Data access level
- Onsite service requirement

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification required | provides: identity and ownership confirmation]
2. If `onsite_service` is `true`:
   - Inspect Check F (Onsite staff credentials) to verify staff credentials
3. If `settlement_channel` is `direct`:
   - Inspect Check C (Direct settlement documents) for document verification
4. If `settlement_channel` is `platform`:
   - Inspect Check D (Platform payment authorization) for platform verification
5. Inspect Check E (Data processing terms) to verify data handling policies

## Verification
Confirm entity verification checks (A/B) are completed first, then conditional checks based on application attributes. Validate that all required checks are applied in the correct order.

## Constraints / Guardrails
- Entity checks (A/B) must precede all other checks
- Onsite service check (F) requires physical presence
- Payment checks (C/D) depend on settlement channel
- Data processing check (E) is always required
- Cannot bypass mandatory entity verification

## Output
Evidence IDs and findings for all applied checks, with entity verification results first
