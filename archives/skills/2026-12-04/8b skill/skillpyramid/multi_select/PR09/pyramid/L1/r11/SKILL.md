---
name: multi-select-pr09-r11
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

# Supplier Application Review Rules with Reused Atomic Checks

## Purpose
Apply review rules for supplier applications using atomic checks for entity identity (Check A) and onsite staff credentials (Check F).

## When to Use
- When evaluating applicability of checks based on application attributes
- When needing to reuse atomic validation for entity identity and credentials

## Inputs / Expected Context
- Application ID
- `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` attributes
- Applicant name and credential information for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: always | provides: Entity identity verification and onsite credential check]
2. For other checks:
   - Check B: If `supplier_tier == "premium"`
   - Check C: If `settlement_channel == "direct"`
   - Check D: If `settlement_region == "domestic"` or `data_access != "none"`
   - Check E: If `data_access != "none"`
3. Collect findings from all applicable checks
4. Submit report with findings and evidence IDs

## Verification
- Confirm atomic check findings for A and F
- Validate other checks against attribute conditions
- Ensure all applicable checks are included in the report

## Constraints / Guardrails
- Always use atomic checks for A and F
- Maintain separate workflows for other checks
- Must inspect all applicable checks even if one fails

## Output
- Complete review report with findings from all applicable checks
- Evidence IDs from inspections
- Approval or request for changes based on findings
