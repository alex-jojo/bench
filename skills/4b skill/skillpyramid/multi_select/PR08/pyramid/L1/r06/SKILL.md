---
name: multi-select-pr08-r06
description: |
  Supplier Review Applicability Rules
---

# Supplier Review Applicability Rules

## Purpose
Delegates check applicability determination to a standardized rule set, ensuring consistency in evaluating supplier applications based on public attributes.

## When to Use
- When determining which supplier review checks (A–F) apply
- When needing a reusable rule set for check applicability
- When evaluating supplier applications against standardized criteria

## Inputs / Expected Context
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
[reuse skill: check-applicability-rules | when: evaluating check applicability | provides: standardized check determination]

## Verification
- Confirm checks are applied based on attribute values
- Validate that no check is applied when its condition is not met
- Ensure checks are only applied when their respective attributes are satisfied

## Constraints / Guardrails
- Each check depends on at most two public attributes
- Always apply checks A and B regardless of attributes
- Check C and D are mutually exclusive based on settlement_channel
- Check E applies only when data_access is not "none"
- Check F applies only when onsite_service is "true"

## Output
- Array of applicable checks (A–F) based on attribute values
- Finding and evidence IDs for each applicable check
- Decision: approve or request_changes based on findings
