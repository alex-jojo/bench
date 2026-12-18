---
name: multi-select-pr03-r02
description: |
  Provisional Skill for Supplier Application Review with Check A Reuse
---

# Provisional Skill for Supplier Application Review with Check A Reuse

## Purpose
Apply conditional checks for supplier application review while always requiring entity identity verification (Check A).

## When to Use
When reviewing supplier applications with conditional checks for settlement channel, onsite service, data access, and settlement region, while always requiring entity identity verification.

## Inputs / Expected Context
- Application attributes: settlement_channel, onsite_service, data_access, settlement_region, supplier_tier
- Entity verification record containing applicant name and credential name

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. Evaluate conditional checks based on attribute values:
   - Check C (Direct settlement documents) if settlement_channel = direct
   - Check D (Platform payment authorization) if settlement_channel = platform
   - Check F (Onsite staff credentials) if onsite_service = true
   - Check E (Data processing terms) if data_access ≠ none
   - Check B (Account ownership) if settlement_region = overseas
3. Collect findings and evidence IDs from all applicable checks
4. Submit report with findings and decision (approve/request_changes)

## Verification
Confirm all required checks are applied, with Check A always executed first. Validate conditional checks match attribute-based rules.

## Constraints / Guardrails
- Check A must be applied unconditionally before any other checks
- Conditional checks must follow specified attribute-based rules
- Cannot skip Check A or override its mandatory execution

## Output
Report containing findings from all applicable checks, including entity identity verification results
