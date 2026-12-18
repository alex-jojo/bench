---
name: multi-select-pr09-r15
description: |
  Supplier Application Check Applicability Rules with Entity Verification Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks for supplier applications using entity verification and conditional logic for other checks.

## When to Use
When evaluating supplier applications for required checks based on attributes like settlement_channel, data_access, and onsite_service.

## Inputs / Expected Context
- Application ID
- Supplier attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification required | provides: entity identity and account ownership checks]
2. Apply Check F (Onsite staff credentials) if `onsite_service = true`
3. For other checks (C, D, E):
   - Check C: Apply when `settlement_region = overseas` and `settlement_channel = direct`
   - Check D: Apply when `settlement_channel = platform`
   - Check E: Apply when `data_access = anonymous` or `data_access = personal`
4. Submit report with all applicable checks, findings, and evidence IDs
5. Use `request_changes` if any finding is defective

## Verification
Confirm entity verification is completed first, then validate conditional checks against attribute values. Ensure all findings match evidence IDs from inspections.

## Constraints / Guardrails
- Entity verification is mandatory and attribute-agnostic
- Conditional checks (C, D, E) depend on specific attribute combinations
- Must inspect all applicable checks before submission
- Cannot bypass entity verification requirements

## Output
Report with applicable checks, findings, evidence IDs, and decision (approve/request_changes)
