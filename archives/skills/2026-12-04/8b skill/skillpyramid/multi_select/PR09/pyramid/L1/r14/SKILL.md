---
name: multi-select-pr09-r14
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

# Supplier Application Review Rules with Reused Atomic Checks

## Purpose
Apply review checks for supplier applications using atomic validation skills for entity identity (Check A) and onsite staff credentials (Check F), while retaining distinct logic for other checks (B, C, D, E).

## When to Use
- When reviewing supplier applications with mandatory entity verification and conditional onsite staff validation
- For applications where Check A is always required and Check F depends on `onsite_service == true`

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `supplier_tier` for Check B
- `settlement_channel` and `data_access` for Checks C and D
- `data_access` for Check E
- Applicant name and credential data for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: `onsite_service == true` or always | provides: Entity identity verification and onsite staff credential checks]
2. **Check B**: If `supplier_tier == "premium"`, verify account ownership consistency
3. **Check C**: If `settlement_channel == "direct"` and `data_access == "anonymous"`, validate direct settlement documents
4. **Check D**: If `settlement_channel == "platform"`, confirm platform payment authorization
5. **Check E**: If `data_access == "personal"`, verify data processing terms compliance
6. Collect findings from all applicable checks

## Verification
- Confirm Check A and F results from the reused skill
- Validate Check B, C, D, E findings against application attributes
- Ensure all required checks are applied based on applicability rules

## Constraints / Guardrails
- Always use the shared skill for Check A and F
- Maintain distinct logic for other checks (B, C, D, E)
- Must inspect all checks even if the shared skill returns defective findings
- Cannot modify the shared skill's conditions or workflow

## Output
- Combined findings from all checks
- Evidence IDs from inspections
- Decision: `approve` if no defective findings, `request_changes` otherwise
