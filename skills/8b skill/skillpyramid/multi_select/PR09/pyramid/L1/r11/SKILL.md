---
name: supplier-entity-verification
description: |
  Verifies applicant identity and account ownership through mandatory checks and conditional validations
---

# Supplier Entity Verification

## Purpose
Verifies the applicant's identity (Check A) and account ownership (Check B) through mandatory checks, and applies conditional validations for other checks (C-F) based on application attributes.

## When to Use
Always required for all supplier applications, regardless of attributes.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID
- Settlement channel, region, data access, and onsite service attributes

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always required | provides: entity verification]
2. Inspect Check F (Onsite Staff Credentials) if `onsite_service` is `true`
3. Inspect Check C (Direct Settlement Documents) if `settlement_channel` is `direct`
4. Inspect Check D (Platform Payment Authorization) if `settlement_region` is `domestic`
5. Inspect Check E (Data Processing Terms) if `data_access` is `anonymous` or `personal`
6. Collect findings and evidence IDs for all applicable checks
7. Submit report with findings and decision

## Verification
Confirm mandatory checks (A, B) are applied via the shared skill and findings are consistent with evidence. Verify conditional checks (C-F) are applied based on attribute values.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies for checks A and B
- Conditional checks (C-F) depend on specific attribute values
- Must be completed before other checks

## Output
Evidence IDs and findings for entity verification and conditional checks
