---
name: multi-select-pr08-r13
description: |
  Supplier Application Review Rules with Shared Channel Check
---

# Supplier Application Review Rules with Shared Channel Check

## Purpose
Applies review rules for supplier applications, delegating settlement-channel-based check applicability to a shared skill.

## When to Use
Use this skill when evaluating supplier applications with settlement_channel attributes requiring Check C (direct) or Check D (platform) applicability determination.

## Inputs / Expected Context
- settlement_channel: string ("direct" or "platform")
- data_access: string ("anonymous", "personal", or "none")
- onsite_service: boolean (true or false)

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is direct or platform | provides: check applicability based on channel]
2. For Check E, inspect only if data_access is "anonymous"
3. For Check F, inspect only if onsite_service is true
4. Submit report with applicable checks and findings

## Verification
Confirm the settlement_channel value and ensure correct check applicability determination. Validate that inspection results include proper findings and evidence IDs for all applicable checks.

## Constraints / Guardrails
- Requires valid settlement_channel, data_access, and onsite_service attributes
- Delegates check applicability logic to shared skill
- Does not handle checks A and B due to unresolved attribute dependencies

## Output
- check_id: "C", "D", "E", or "F" (based on applicability)
- finding: inspection result
- evidence_id: identifier from inspection material
