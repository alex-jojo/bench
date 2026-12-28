---
name: multi-select-pr08-r03
description: |
  Check C Applicability Based on Settlement Channel (reused from check-applicability-rules)
---

# Check C Applicability Based on Settlement Channel

## Purpose
Delegates to the canonical check-applicability-rules skill to determine if Check C (Direct settlement documents) applies based on the settlement_channel attribute.

## When to Use
- When evaluating supplier applications for Check C applicability
- When determining if Check C should be inspected based on settlement_channel
- When needing a standardized way to apply check applicability rules

## Inputs / Expected Context
- settlement_channel (direct/platform)
- settlement_region (domestic/overseas)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
[reuse skill: check-applicability-rules | when: settlement_channel is "direct" | provides: Check C applicability]
[reuse skill: check-applicability-rules | when: settlement_channel is "platform" | provides: Check D applicability]

## Verification
- Confirm Check C is applied when settlement_channel = "direct"
- Validate Check D is applied when settlement_channel = "platform"
- Ensure checks are only applied when their respective attributes are satisfied

## Constraints / Guardrails
- Delegates to check-applicability-rules for all check applicability decisions
- Maintains mutual exclusivity between Check C and D based on settlement_channel
- Preserves all original verification constraints from the canonical skill

## Output
- Finding and evidence ID for Check C if settlement_channel = "direct"
- Finding and evidence ID for Check D if settlement_channel = "platform"
- Decision: approve or request_changes based on findings
