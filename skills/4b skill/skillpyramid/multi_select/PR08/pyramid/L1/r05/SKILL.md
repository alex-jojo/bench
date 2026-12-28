---
name: supplier-review-check-applicability
description: |
  Determines applicable checks based on public attributes using a reusable rule set
---

# Supplier Review Check Applicability

## Purpose
Identifies which supplier review checks (A–F) apply based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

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
[reuse skill: check-applicability-rules | when: determining applicable checks | provides: list of applicable checks]

1. For each applicable check identified by the reusable rule set:
   - Inspect the check using the inspect tool
   - Record findings and evidence IDs
   - Apply the findings to the final decision

2. Compile all findings into a report
3. Make a decision: approve or request_changes based on findings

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
