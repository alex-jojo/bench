---
name: multi-select-pr08-r14
description: |
  Supplier Review Check Applicability Rules (reused from check-applicability-rules)
---

# Supplier Review Check Applicability Rules

## Purpose
Delegates check applicability determination to a standardized skill that evaluates five public attributes to identify which checks (A–F) apply.

## When to Use
- When determining which supplier review checks (A–F) apply based on public attributes
- When needing a reusable, consistent method for check applicability
- When the review process requires dynamic check selection based on attribute values

## Inputs / Expected Context
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
[reuse skill: check-applicability-rules | when: evaluating check applicability | provides: check selection based on public attributes]
1. Call check-applicability-rules with the five public attributes to determine applicable checks
2. For each applicable check, perform the inspection as defined in the check's specification
3. Aggregate findings, evidence IDs, and decision criteria
4. Submit the report with the final decision (approve/request_changes)

## Verification
- Confirm checks are applied only when their conditions are met
- Validate that no check is applied when its condition is not satisfied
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
