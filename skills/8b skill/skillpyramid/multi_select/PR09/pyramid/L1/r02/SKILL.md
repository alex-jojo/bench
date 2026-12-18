---
name: multi-select-pr09-r02
description: |
  Supplier Application Review Rules with delegated entity verification
---

# Supplier Application Review Rules

## Purpose
Apply review checks to supplier applications using delegated entity verification skills.

## When to Use
When reviewing supplier applications according to the fixed policy. Always requires entity verification checks.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID
- Settlement region and channel
- Data access type
- Onsite service status
- Supplier tier

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification | provides: identity and ownership checks]
2. For settlement-related checks:
   - If settlement_region is domestic, inspect Check C
   - If settlement_channel is platform, inspect Check D
3. For data access checks:
   - If data_access is personal, inspect Check E
4. For onsite service checks:
   - If onsite_service is true, inspect Check F
5. Record findings and evidence IDs for all applicable checks
6. Submit report with findings and decision

## Verification
Confirm all required checks are applied, with evidence IDs and findings consistent with material.

## Constraints / Guardrails
- Entity verification checks are always required
- Other checks depend on specific attribute combinations
- Must inspect all applicable checks before submitting

## Output
Evidence IDs and findings for all applicable checks, with decision to approve or request changes
