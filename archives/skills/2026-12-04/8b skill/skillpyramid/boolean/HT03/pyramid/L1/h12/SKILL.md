---
name: HT-ht03-h12
description: |
  Determines contract hotel for trip with conditions c, d, and f satisfied using shared condition evaluation workflow
---

# HT-ht03-h12 Hotel Selection

## Purpose
Selects the contract hotel for trips where conditions c (trip duration), d (arrival time), and f (party size) are satisfied by delegating to the shared condition evaluation workflow.

## When to Use
- When conditions c, d, and f are true
- When the shared condition evaluation workflow is available
- When hotel selection depends on the first true condition in priority order

## Inputs / Expected Context
- Scheduled check-in date and time
- Trip duration (c condition)
- Arrival time (d condition)
- Party size (f condition)
- Reuse reference to condition-evaluation-workflow

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → c → d → e → f | provides: first true condition mapping]
2. Select hotel based on the first true condition result from the workflow
3. If all conditions are false, default to Qinglan Hotel (as defined in the shared workflow)

## Verification
- Confirm the hotel selected matches the first true condition's mapping
- Ensure Qinglan Hotel is used as default when all conditions are false
- Validate workflow reuse reference is correctly implemented

## Constraints / Guardrails
- Must use the shared condition-evaluation-workflow for condition checks
- Cannot override the workflow's default behavior
- Only applicable when conditions c, d, and f are true
- Requires proper context for all input parameters
