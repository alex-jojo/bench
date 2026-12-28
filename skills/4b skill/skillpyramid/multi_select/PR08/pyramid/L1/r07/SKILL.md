---
name: supplier-review-check-rules
description: |
  Determines applicable checks based on public attributes using a shared rule set
---

# Supplier Review Check Rules

## Purpose
Applies check applicability rules based on public attributes by delegating to a standardized rule set.

## When to Use
- When evaluating supplier applications for review checks
- When determining which checks to inspect based on attribute values
- When needing a standardized way to apply check applicability rules

## Inputs / Expected Context
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
1. [reuse skill: check-applicability-rules | when: supplier_tier is premium | provides: Check A applicability]
2. [reuse skill: check-applicability-rules | when: supplier_tier is premium | provides: Check B applicability]
3. [reuse skill: check-applicability-rules | when: settlement_channel is platform | provides: Check D applicability]
4. [reuse skill: check-applicability-rules | when: data_access is personal | provides: Check E applicability]
5. [reuse skill: check-applicability-rules | when: onsite_service is true | provides: Check F applicability]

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
