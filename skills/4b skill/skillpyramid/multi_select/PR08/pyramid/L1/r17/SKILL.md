---
name: multi-select-pr08-r17
description: |
  Skill: Supplier Application Check Applicability Rules
---

# Supplier Application Check Applicability Rules

## Purpose
Delegates check applicability determination to a standardized rule set for supplier reviews.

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
1. [reuse skill: check-applicability-rules | when: evaluating supplier application attributes | provides: check applicability determination]
2. Apply findings from the reused skill to identify applicable checks (A–F)
3. Inspect each applicable check with the inspect tool
4. Submit report with findings, evidence IDs, and decision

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
