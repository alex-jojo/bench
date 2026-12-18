---
name: multi-select-pr09-r07
description: |
  Supplier Application Review Rules with Entity Verification Reuse
---

# Supplier Application Review Rules

## Purpose
Apply review checks to supplier applications, delegating core entity verification to a shared skill.

## When to Use
For all supplier applications requiring review checks, with mandatory entity verification.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID
- Settlement region and channel
- Data access type
- Onsite service status
- Supplier tier

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always required | provides: entity verification]
2. For other checks:
   - Check C (Direct settlement documents) if settlement_channel == "direct"
   - Check D (Platform payment authorization) if settlement_channel == "platform"
   - Check E (Data processing terms) if data_access != "none"
   - Check F (Onsite staff credentials) if onsite_service == true
3. Record findings and evidence IDs for all applicable checks
4. Submit report with findings

## Verification
Confirm entity verification is handled by the shared skill and other checks are applied based on attributes.

## Constraints / Guardrails
- Entity verification is always required with no attribute dependencies
- Other checks depend on specific attribute combinations
- Must complete all applicable checks before submission

## Output
Evidence IDs and findings for all applicable checks, with entity verification handled by the shared skill
