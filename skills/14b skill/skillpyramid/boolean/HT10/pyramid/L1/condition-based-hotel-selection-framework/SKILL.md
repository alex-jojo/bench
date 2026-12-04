---
name: condition-based-hotel-selection-framework
description: |
  High-level schema for selecting hotels using a reusable condition-evaluation logic component.
---

# Condition-Based Hotel Selection Framework

## Purpose
Provide a structured approach to determine the appropriate contract hotel by delegating to a reusable condition-evaluation logic component that follows a strict sequence of condition checks.

## When to Use
When processing business trip itineraries to assign a contract hotel, leveraging a pre-built atomic capability for ordered condition evaluation.

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule, travel mode, arrival time, destination visit status, group size)
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
1. [reuse skill: condition-evaluation-logic | when: processing trip itinerary | provides: hotel selection based on condition evaluation]
2. Receive the selected hotel from the condition-evaluation-logic component
3. Validate the selection against the predefined hotel options

## Verification
Confirm that the selected hotel aligns with the first true condition in the evaluation sequence, or the default if all conditions are false. Validate against the condition-evaluation-logic component's output.

## Constraints / Guardrails
- The condition-evaluation-logic component must be used for all hotel selections
- No manual overrides of the evaluation sequence are allowed
- Default hotel is only used when all conditions are explicitly false
- Lower-level skills must be consulted by the condition-evaluation-logic component for specific condition-to-hotel logic

## Output
A selected hotel from the set {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on the first true condition in the evaluation sequence or the default when all conditions are false.
