---
name: supplier-check-applicability-rules
description: |
  Determine applicable checks for supplier applications based on attribute dependencies
---

# Supplier Check Applicability Rules

## Purpose
Identify which checks are required for a supplier application based on attribute values and trigger the appropriate verification processes.

## When to Use
When evaluating a supplier application, this skill determines which checks to perform based on the application's attributes.

## Inputs / Expected Context
- Application ID
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always required | provides: entity verification]
2. Inspect Check C (Direct settlement documents) if `settlement_channel == "direct"`
3. Inspect Check E (Data processing terms) if `data_access == "personal"`
4. Inspect Check D (Platform payment authorization) if `settlement_channel == "platform"`
5. Inspect Check F (Onsite staff credentials) if `onsite_service == true`
6. Aggregate findings from all applicable checks
7. Submit report with findings and decision

## Verification
Confirm that checks are only triggered when their attribute conditions are met and that the shared entity checks are always executed.

## Constraints / Guardrails
- Always require entity verification (A/B) through the shared skill
- Attribute-dependent checks (C-E, D-F) must follow their specific conditions
- Cannot be used as a standalone verification skill
- Must be used in conjunction with the entity verification skill

## Output
Evidence IDs and findings for all applicable checks, including entity verification results
