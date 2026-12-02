---
name: multi-select-pr09-r05
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

### Supplier Application Review Rules

**Applicability Rules with Reused Atomic Checks**  
This skill delegates Check A (Entity Identity) and Check F (Onsite Staff Credentials) to the atomic skill `check-a-and-f-identity-and-credentials`. Other checks (B, C, D, E) retain their original logic.

## Purpose
Determine applicable checks for supplier applications using reusable atomic operations for entity identity and onsite credentials.

## When to Use
- Always requires Check A (Entity Identity)
- Requires Check F (Onsite Staff Credentials) when `onsite_service == true`
- Check B (Account Ownership) when `data_access == 'anonymous'`

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `data_access` value (none, anonymous, personal)
- `applicant_name`, `credential_name` for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: always required for Check A | provides: entity identity verification]
2. [reuse skill: check-a-and-f-identity-and-credentials | when: onsite_service == true | provides: onsite staff credential validation]
3. If `data_access == 'anonymous'`, apply Check B (Account Ownership)
4. Inspect remaining checks (C, D, E) based on additional attributes
5. Submit report with findings and decision

## Verification
- Confirm Check A passes via credential match
- Verify Check F credentials when `onsite_service == true`
- Validate Check B for anonymous data access

## Constraints / Guardrails
- Always requires Check A regardless of attributes
- Check F depends solely on `onsite_service` value
- Check B remains in this skill as it's not delegated
- Other checks (C, D, E) require separate implementation

## Output
- Findings from Check A, F (via reused skill)
- Check B findings if applicable
- Evidence IDs from successful inspections
- Final decision: approve or request_changes
