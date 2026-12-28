---
name: group-expansion-and-publish
description: |
  A canonical skill combining group expansion and publication workflows for accounts, periods, or stores.
---

# Group Expansion and Publish

## Purpose
A canonical skill for expanding a specific group (account, period, or store) and publishing the worksheet once expansion is confirmed.

## When to Use
Tasks requiring group expansion followed by publication, regardless of the specific group type.

## Inputs / Expected Context
- A specific group to expand (account, period, or store)
- The required output from the expansion (e.g., account_expanded, period_expanded, store_expanded)
- Deliverable criteria for publication
- Available processing tools: expand_account, expand_period, expand_store
- Publication constraints: single-use processing, expansion output availability

## Workflow
1. Select the target group type (account, period, or store)
2. Apply the corresponding expansion tool (expand_account, expand_period, or expand_store)
3. Verify the expanded output is present on the worksheet
4. Confirm expansion output meets publication criteria
5. Execute publication using the publish tool

## Verification
- Check for presence of group-specific expansion output (account_expanded, period_expanded, store_expanded)
- Validate that expansion output meets deliverable requirements
- Ensure no previously applied expansion tools are present

## Constraints / Guardrails
- Group must be expandable and have valid expansion output
- Publication only allowed after confirmed expansion output
- Single-use processing prevents reapplication of expansion tools
- No overlapping expansion operations allowed
- Publication requires complete expansion output availability

## Output
Published worksheet containing expanded group data and confirmed deliverable status
