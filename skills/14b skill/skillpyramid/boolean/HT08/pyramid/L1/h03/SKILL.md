---
name: HT-ht08-h03
description: |
  Select hotel based on condition (b AND d) if applicable, with condition a evaluated first using shared logic
---

# Hotel Selection with Priority for Condition A

## Purpose
Select the appropriate hotel by first evaluating condition a (meeting time) using a shared reusable check, then applying specific condition logic if a is false.

## When to Use
When determining the contract hotel for a business trip itinerary, following the priority of evaluating condition a first.

## Inputs / Expected Context
- Lead guest's final intercity leg details
- Arrival time at destination (local time)
- Scheduled check-in date
- Meeting start time (local to destination)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: initial hotel selection | provides: condition a evaluation]
2. If condition a is true, select hotel based on a's mapping (not explicitly defined in this skill)
3. If condition a is false, check if (b = true AND d = true)
   - If true, select **Yunbo Hotel**
   - If false, proceed to evaluate remaining conditions
4. If all conditions are false, use the default **Qinglan Hotel**

## Verification
- Confirm condition a was evaluated first using the shared skill
- Validate that (b AND d) logic correctly maps to Yunbo Hotel when applicable
- Ensure default hotel is used when no conditions are met

## Constraints / Guardrails
- Condition a evaluation must be performed before any other condition checks
- This skill does not define hotel mappings for condition a explicitly
- The default hotel (**Qinglan Hotel**) is only used when all conditions fail

## Output
Selected hotel name based on evaluation of conditions in priority order
