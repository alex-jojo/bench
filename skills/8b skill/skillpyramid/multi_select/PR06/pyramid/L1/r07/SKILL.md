---
name: multi-select-pr06-r07
description: |
  Handles check applicability for supplier applications, reusing mandatory entity identity verification and applying other checks based on attributes
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks are required for supplier applications by reusing mandatory entity identity verification and applying attribute-dependent checks for settlement methods, data access, and onsite service requirements.

## When to Use
When evaluating supplier applications, this skill delegates entity identity verification to a shared component and applies attribute-specific checks for settlement methods, data access, and onsite service requirements.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Account owner's entity ID
- Applicant's entity ID

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. If Check A passes, evaluate attribute-dependent checks:
   - For settlement_channel = platform: Inspect Check D (Platform payment authorization)
   - For onsite_service = true and supplier_tier = premium: Inspect Check F (Onsite staff credentials)
   - For data_access = anonymous or personal: Inspect Check E (Data processing terms)
   - For settlement_region = overseas: Inspect Check C (Direct settlement documents)
3. Submit report after inspecting all applicable checks, even if defects are found.

## Verification
- Confirm that entity identity verification (Check A) is performed through the shared skill.
- Validate that attribute-dependent checks (C, D, E, F) are applied based on the application's specific attributes.
- Ensure all findings are consistent with the application's context.

## Constraints / Guardrails
- Entity identity verification (Check A) must always be executed through the shared skill.
- Attribute-dependent checks (C, D, E, F) are only required when their conditions are met.
- No exceptions or conditional dependencies are allowed for mandatory checks.

## Output
- Findings from entity identity verification (Check A) and attribute-dependent checks (C, D, E, F) as applicable.
- Decision to approve or request changes based on inspection results.
