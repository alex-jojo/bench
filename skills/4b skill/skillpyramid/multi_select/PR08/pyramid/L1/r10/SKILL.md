---
name: multi-select-pr08-r10
description: |
  Supplier Application Check Applicability Rules
---

# Supplier Application Check Applicability Rules

## Purpose
Delegates to a standardized skill for determining which review checks apply based on public attributes, ensuring consistency across supplier evaluations.

## When to Use
- When evaluating supplier applications for check applicability
- When needing a centralized rule engine for check determination
- When requiring standardized applicability logic across multiple applications

## Inputs / Expected Context
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
[reuse skill: check-applicability-rules | when: evaluating supplier applications | provides: check applicability rules based on public attributes]

## Verification
- Confirm checks are applied based on attribute values
- Validate that no check is applied when its condition is not met
- Ensure checks are only applied when their respective attributes are satisfied

## Constraints / Guardrails
- Depends on check-applicability-rules for all applicability decisions
- Maintains policy constraints: each check depends on at most two attributes
- Ensures checks A and B are always required
- Enforces mutual exclusivity between Check C/D based on settlement_channel
- Requires Check E when data_access is not "none"
- Requires Check F when onsite_service is "true"

## Output
- Array of applicable checks (A–F) based on attribute values
- Finding and evidence IDs for each applicable check
- Decision: approve or request_changes based on findings
