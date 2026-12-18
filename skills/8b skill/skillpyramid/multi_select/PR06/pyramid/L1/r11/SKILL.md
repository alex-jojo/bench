---
name: multi-select-pr06-r11
description: |
  Supplier Application Review Rules with Reused Entity Identity Check
---

# Supplier Application Review Rules

## Purpose
Applies conditional checks for platform payments, data processing, and onsite services while reusing entity identity verification.

## When to Use
When reviewing supplier applications with attributes indicating platform settlement, personal data access, or onsite service requirements. Always required entity identity verification is automatically applied.

## Inputs / Expected Context
- Application attributes: `settlement_channel`, `data_access`, `onsite_service`
- Applicant credentials and entity information
- Account owner details

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity verification]
2. If `settlement_channel` is `platform` → inspect **D** (Platform Payment Authorization)
3. If `data_access` is `personal` → inspect **E** (Data Processing Terms)
4. If `onsite_service` is `true` → inspect **F** (Onsite Staff Credentials)
5. Submit report with findings and evidence IDs from inspections

## Verification
- Confirm entity identity verification (A) is executed with no attribute dependencies
- Validate conditional checks (D/E/F) against their respective attribute triggers
- Ensure defective findings trigger `request_changes` decision

## Constraints / Guardrails
- Entity identity verification (A) must execute regardless of other attributes
- Conditional checks (D/E/F) only apply when their attribute triggers are met
- No exceptions for required checks; all must be inspected

## Output
- Findings from entity identity verification (A) and conditional checks (D/E/F)
- Report with `approve` or `request_changes` decision based on defectiveness
