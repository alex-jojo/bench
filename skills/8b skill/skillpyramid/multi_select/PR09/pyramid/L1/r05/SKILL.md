---
name: multi-select-pr09-r05
description: |
  Supplier Application Review Rules with Shared Entity Verification
---

## Purpose
Review supplier applications using core entity verification checks and conditional service validation.

## When to Use
For all supplier applications. Always requires entity identity (Check A) and account ownership (Check B) verification. Inspects Check F (onsite staff credentials) when onsite_service is true.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID
- Onsite service status (onsite_service)

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always | provides: entity and account verification]
   - Inspect Check A (Entity Identity) to verify applicant's name matches credential
   - Inspect Check B (Account Ownership) to verify applicant's entity ID matches account owner
2. If onsite_service == true:
   - Inspect Check F (Onsite Staff Credentials) to verify staff credentials
3. Record findings and evidence IDs for all applicable checks
4. Submit report with findings and decision (approve/request_changes)

## Verification
Confirm both Check A and Check B are applied. For onsite_service: true, verify Check F is inspected.

## Constraints / Guardrails
- Always requires Check A and Check B regardless of attributes
- Check F only applies when onsite_service == true
- Must complete entity verification checks before other assessments
- No attribute dependencies for core identity/account checks

## Output
Evidence IDs and findings for entity identity (Check A), account ownership (Check B), and onsite staff credentials (Check F) if applicable
