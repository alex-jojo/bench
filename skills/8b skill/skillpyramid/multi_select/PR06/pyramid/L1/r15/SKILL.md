---
name: multi-select-pr06-r15
description: |
  Supplier Review Applicability Rules with Shared Checks
---

# Supplier Review Applicability Rules with Shared Checks

## Purpose
Determines which checks to perform during supplier application reviews using shared mandatory checks and conditional rules based on application attributes.

## When to Use
When reviewing supplier applications to determine applicable checks. Always requires entity identity and account ownership verification (Checks A and B) for all applications.

## Inputs / Expected Context
- Application attributes: settlement_channel, settlement_region, onsite_service, data_access, supplier_tier
- Applicant's entity name and credential
- Account owner's entity ID
- Applicant's entity ID

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
   - Execute Check A (Entity Identity) for all applications
   - Verify entity name matches credential

2. [reuse skill: check-b-account-ownership | when: always | provides: account ownership verification]
   - Execute Check B (Account Ownership) for all applications
   - Verify applicant ID matches account owner ID

3. Inspect conditional checks based on attributes:
   - If settlement_channel is platform → inspect Check D (Platform Payment Authorization)
   - If settlement_region is overseas → inspect Check C (Direct Settlement Documents)
   - If onsite_service is true → inspect Check F (Onsite Staff Credentials)
   - If data_access is personal → inspect Check E (Data Processing Terms)

4. Submit report with findings from all inspected checks
   - Approve if all required checks pass
   - Request changes if any defective findings are identified

## Verification
- Confirm shared checks (A/B) are always executed
- Validate conditional checks align with attribute values
- Ensure report includes findings from all inspected checks

## Constraints / Guardrails
- Must always execute Checks A and B regardless of other attributes
- Conditional checks (C/D/E/F) depend on specific attribute combinations
- No attribute dependencies for mandatory checks

## Output
- Findings from all inspected checks
- Decision to approve or request changes based on results
