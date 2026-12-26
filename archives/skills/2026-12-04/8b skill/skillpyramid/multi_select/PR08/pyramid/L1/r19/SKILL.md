---
name: multi-select-pr08-r19
description: |
  Supplier Application Review Rules with reuse of settlement-channel-check-applicability
---

# Supplier Application Review Rules

## Purpose
Defines the workflow for reviewing supplier applications, including reuse of a shared skill to determine applicability of settlement-channel-specific checks.

## When to Use
Use this skill when evaluating supplier applications with attributes `settlement_channel`, `onsite_service`, `data_access`, and `supplier_tier`.

## Inputs / Expected Context
- settlement_channel: "direct" or "platform"
- onsite_service: boolean
- data_access: "none", "anonymous", or "personal"
- supplier_tier: "standard" or "premium"

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: evaluating settlement_channel | provides: check applicability for C/D]
2. Inspect checks A (Entity identity) and B (Account ownership) always required.
3. Inspect check E (Data processing terms) when `data_access` is "anonymous".
4. Inspect check F (Onsite staff credentials) when `onsite_service` is true.
5. Submit report with findings and decision (`approve` if no defects, `request_changes` if any check fails).

## Verification
Confirm all required checks are inspected based on attribute values. Validate that the shared skill correctly delegates to C or D based on `settlement_channel`.

## Constraints / Guardrails
- Requires complete attribute values for proper evaluation
- Does not handle checks beyond A, B, E, F
- Shared skill handles C/D applicability exclusively

## Output
- Check results for A, B, E, F
- Decision: "approve" or "request_changes"
