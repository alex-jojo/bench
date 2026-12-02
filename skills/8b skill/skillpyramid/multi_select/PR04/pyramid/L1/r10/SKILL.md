---
name: multi-select-pr04-r10
description: |
  Supplier application review with entity identity check prerequisite
---

# Multi-Select PR04 R10: Supplier Application Review

## Purpose
Conduct supplier application review requiring mandatory entity identity verification as a prerequisite, delegating verification to a specialized skill.

## When to Use
When reviewing supplier applications that require entity identity verification as a foundational check, with other attribute-based evaluations.

## Inputs / Expected Context
- Entity ID from application
- Settlement channel type (direct/platform)
- Data access level (none/anonymous/personal)
- Onsite service requirement (true/false)
- Account owner entity ID from records
- Settlement documents details
- Platform payment authorization records
- Data processing terms
- Onsite staff credentials

## Workflow
1. [reuse skill: check-entity-identity | when: applicant_name matches credential_name | provides: entity verification]
2. Verify account ownership by comparing entity IDs
3. Evaluate settlement documents based on channel type
4. Check platform payment authorization with data access restrictions
5. Verify data processing terms based on access level
6. Confirm onsite staff credentials based on service requirements

## Verification
Confirm successful entity verification through inspection evidence and proper delegation of other checks via their respective evidence IDs.

## Constraints / Guardrails
- Entity identity check is mandatory for all applications
- Other checks depend on specific attribute combinations
- No attribute dependencies for entity verification
- Delegated check must be inspected separately

## Output
Evidence IDs from successful inspections of all applicable checks, including entity verification
