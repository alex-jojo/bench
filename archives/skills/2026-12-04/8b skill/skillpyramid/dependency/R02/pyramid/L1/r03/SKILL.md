---
name: dependency-r02-r03
description: |
  Expand account group to produce account_expanded output using shared expansion pattern.
---

# Expand Account Group to Account Expanded Output

## Purpose
Delegate account expansion via the shared group expansion pattern to produce account_expanded output and enable immediate publication.

## When to Use
- The deliverable explicitly requires account_expanded output
- The worksheet already contains the base batch (starting_stock)
- No additional preprocessing (e.g., dictionary loading) is required

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (starting_stock)
- Sufficient work units to execute the expand_account tool and publish

## Workflow
1. [reuse skill: expand-group-to-expanded-output | when: account group expansion | provides: account_expanded output]
2. Confirm account_expanded is available in the worksheet
3. Call publish to submit the deliverable

## Verification
- Confirm account_expanded output is present after expansion
- Ensure publish is called successfully without voiding the candidate

## Constraints / Guardrails
- Only applicable for account group expansion
- Assumes base worksheet is preloaded
- Irreversible failure if group expansion fails

## Output
The worksheet containing account_expanded output, published as the deliverable
