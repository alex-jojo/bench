---
name: multi-select-pr08-r19
description: |
  Supplier Review Check Applicability Rules
---

# Supplier Review Check Applicability Rules

## Purpose
Provides standardized rules for determining which supplier review checks (A–F) apply based on public attributes, delegating logic to a dedicated check applicability skill.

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
1. [reuse skill: check-applicability-rules | when: attributes are provided | provides: applicable checks]
2. Apply findings from check-applicability-rules to determine which checks to inspect
3. Include checks A, B, C, E, F (as applicable) based on attribute values
4. Decision: request_changes if any check (e.g., F) has a defect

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
