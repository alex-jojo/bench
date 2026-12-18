---
name: multi-select-pr07-r19
description: |
  Supplier application review with mandatory checks A and B, and conditional checks C-F
---

# Supplier Application Review (R19)

## Purpose
Review supplier applications by first executing always-required checks A and B, then conditionally inspecting checks C-F based on application attributes.

## When to Use
- For supplier applications requiring entity verification
- When account ownership validation is mandatory
- Before evaluating conditional checks (C-F)

## Inputs / Expected Context
- Application ID
- Applicant name and credential name
- Applicant entity ID and account owner entity ID
- Settlement channel, region, data access, and onsite service attributes

## Workflow
1. [reuse skill: always-required-checks | when: entity verification required | provides: mandatory checks A and B]
2. If any mandatory check fails, request changes before proceeding
3. Inspect conditional checks based on attributes:
   - Check C (Direct Settlement Documents) if `settlement_channel` is `direct`
   - Check F (Onsite Staff Credentials) if `onsite_service` is `true`
   - Check E (Data Processing Terms) if `data_access` is `anonymous`
   - Check A (Entity Identity) if `supplier_tier` is `premium` (reused from always-required-checks)
4. Submit report with findings and evidence IDs
5. Use `request_changes` if any check has defective findings

## Verification
- Confirm mandatory checks A and B are executed first
- Validate conditional checks match attribute conditions
- Ensure report includes all applicable checks with correct evidence IDs

## Constraints / Guardrails
- **Mandatory**: Always execute checks A and B first
- **Attribute Dependency**: Conditional checks (C-F) depend on specific attributes
- **Order Dependency**: Conditional checks occur after mandatory checks
- **No Attribute Combinations**: Only single-attribute dependencies tested

## Output
- `check_id`: "A", "B", "C", "D", "E", or "F" (based on applicability)
- `finding`: "consistent", "mismatch", or specific defect description
- `evidence_id`: From inspect calls
- `decision`: "approve" or "request_changes"
