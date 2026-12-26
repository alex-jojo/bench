---
name: multi-select-pr08-r06
description: |
  Supplier Application Review Rules with Settlement Channel Reuse
---

# Supplier Application Review Rules

## Purpose
Applies review checks to supplier applications based on attribute combinations, delegating settlement channel-specific checks to a reusable skill.

## When to Use
Use this skill when evaluating applications with defined attributes (data_access, supplier_tier, onsite_service, settlement_channel) and needing to apply checks A, B, E, and channel-specific checks C/D.

## Inputs / Expected Context
- data_access: "none", "anonymous", or "personal"
- supplier_tier: "standard" or "premium"
- onsite_service: true or false
- settlement_channel: "direct" or "platform"

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check C or D applicability]
2. Apply Check E if `data_access = "anonymous"` and `supplier_tier = "premium"`.
3. Apply Check A if `supplier_tier = "premium"`.
4. Apply Check B if `onsite_service = false`.
5. Complete all applicable checks regardless of findings.
6. Submit report with findings and evidence IDs.

## Verification
Confirm attribute values and ensure correct checks are applied based on the inferred rules. Validate that channel-specific checks are delegated properly through the shared skill.

## Constraints / Guardrails
- Requires valid attribute values for applicability decisions
- Delegates C/D checks to specialized skill; does not handle them directly
- Maintains policy constraints of at most two attribute dependencies per check

## Output
- check_id: Applicable checks (E, A, B, and delegated C/D)
- evidence_id: From successful inspections of applicable checks
- decision: approve or request_changes based on findings
