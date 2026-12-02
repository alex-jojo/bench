---
name: multi-select-pr08-r18
description: |
  Supplier Application Review Rules with Settlement Channel Check Reuse
---

# Supplier Application Review Rules

## Purpose
Determines applicable checks for supplier applications using reusable settlement channel logic.

## When to Use
Use this skill when reviewing supplier applications with attributes that determine check applicability.

## Inputs / Expected Context
- supplier_tier: "standard" or "premium"
- settlement_channel: "direct" or "platform"
- data_access: "none", "anonymous", or "personal"
- onsite_service: true or false

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check C or D applicability]
2. For premium-tier applications, apply Check A (Entity Identity) and Check B (Account Ownership)
3. For personal data access, apply Check E (Data Processing Terms)
4. For onsite services, apply Check F (Onsite Staff Credentials)
5. Inspect all applicable checks using `inspect(application_id, check_id)`
6. Collect findings and evidence IDs from valid inspections
7. Submit report with `submit_report(application_id, report)` using findings

## Verification
Confirm that checks are applied based on attribute values and that reusable logic is correctly delegated.

## Constraints / Guardrails
- Requires valid settlement_channel value for C/D applicability
- Maintains original rules for A, B, E, F checks
- Delegates C/D logic to specialized skill

## Output
- Report with applicable checks, findings, and evidence IDs
- Decision: approve or request_changes based on findings
