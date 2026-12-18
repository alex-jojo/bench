---
name: multi-select-pr03-r16
description: |
  Supplier Application Check Applicability Rules with Check A reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks to apply based on application attributes and policy rules, with mandatory entity identity verification as a prerequisite.

## When to Use
For all supplier applications during the review process when entity identity verification is required.

## Inputs / Expected Context
- supplier_tier (standard/premium)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- Application ID for inspection
- Applicant's name from the application
- Credential name from the entity verification record

## Workflow
1. [reuse skill: check-a-entity-identity | when: Always required for all supplier applications | provides: Entity identity verification]
   - Verify applicant's name matches credential name
   - Record "consistent" finding for match, "mismatch" for discrepancy

2. Check B (Account Ownership):
   - Applicable when supplier_tier is standard
   - Verify account owner's entity ID matches applicant's

3. Check E (Data Processing Terms):
   - Applicable when data_access is anonymous
   - Confirm purpose limitations, access controls, and deletion terms

4. Conditional Checks:
   - Skip Check C (Direct Settlement Documents) if settlement_channel is platform
   - Skip Check F (Onsite Staff Credentials) if onsite_service is false
   - Inspect Check D (Platform Payment Authorization) only if settlement_channel is platform

## Verification
- Confirm Check A is applied unconditionally before other checks
- Validate findings against evidence for all applicable checks
- Ensure conditional checks align with attribute values

## Constraints / Guardrails
- Check A must always be applied first and unconditionally
- Other checks follow explicit attribute dependencies
- Cannot override policy-based applicability rules
- All checks must be inspected even if Check A shows mismatch

## Output
- List of applicable checks with findings and evidence IDs
- Decision: approve or request_changes based on consistency
