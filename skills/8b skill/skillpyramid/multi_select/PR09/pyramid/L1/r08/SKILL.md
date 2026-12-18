---
name: multi-select-pr09-r08
description: |
  Applicability rules for supplier review checks with entity verification reuse
---

# Applicability Rules for Supplier Review Checks

## Purpose
Determine which checks are required based on application attributes while reusing core entity verification checks for all applications.

## When to Use
When evaluating supplier applications, use this skill to determine check applicability based on settlement methods, data access, and service delivery attributes after completing mandatory entity verification.

## Inputs / Expected Context
- Application ID
- Settlement channel (direct/platform)
- Settlement region (domestic/overseas)
- Data access level (none/anonymous/personal)
- Onsite service requirement (true/false)
- Supplier tier (standard/premium)
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always required | provides: entity verification]
2. Inspect Check D (Platform Payment Authorization) if settlement_channel is platform
3. Inspect Check C (Direct Settlement Documents) only if settlement_channel is direct
4. Inspect Check F (Onsite Staff Credentials) if onsite_service is true
5. Record findings and evidence IDs for all applicable checks
6. Submit report with findings and evidence IDs, using request_changes if any findings are defective

## Verification
Confirm core entity checks are applied first, then conditional checks based on attributes. Validate that all applicable checks are inspected and findings are consistent with evidence.

## Constraints / Guardrails
- Always require entity verification checks
- Conditional checks depend on specific attributes
- Must complete core checks before conditional inspections
- No attribute dependencies for entity verification

## Output
Evidence IDs and findings for all applicable checks, with entity verification results from the reused skill
