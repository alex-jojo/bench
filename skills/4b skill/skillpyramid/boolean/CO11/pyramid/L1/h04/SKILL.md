---
name: CO-co11-h04
description: |
  Delegates team determination to a reusable path evaluation skill.
---

# CO-co11-h04

## Purpose
Delegates file path team determination to a reusable capability following ordered evaluation rules.

## When to Use
- When needing to determine ownership team for file paths
- When implementing path-based team assignment logic
- When reusing standardized path evaluation rules

## Inputs / Expected Context
- File path string
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: path starts with sdk/src/payments/ | provides: team assignment based on ordered path evaluation]

## Verification
- Confirm team assignment matches first true condition in ordered evaluation
- Validate deterministic path-based team determination
- Ensure correct delegation to reusable capability

## Constraints / Guardrails
- Conditions must be evaluated in specified order (a → b → c → d → e)
- Team label must be one of allowed options
- Path must be valid and structured according to evaluation rules
- Reuse reference must be properly formatted and contextual

## Output
The correct team label for the file path based on ordered path evaluation rules
