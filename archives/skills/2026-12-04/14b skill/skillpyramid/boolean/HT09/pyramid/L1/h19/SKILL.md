---
name: HT-ht09-h19
description: |
  Select Yunbo Hotel if the lead guest's first visit to the destination city (e) is true
---

# Select Yunbo Hotel for First Visit

## Purpose
Select Yunbo Hotel when the lead guest's first visit to the destination city (condition e) is true and no earlier conditions (a-d) are true.

## When to Use
When the lead guest's first visit (e) is true and conditions a-d are false.

## Inputs / Expected Context
- Business trip itinerary with all six conditions (a-f) evaluated
- Condition e (first visit) is true
- Conditions a-d are false

## Workflow
[reuse skill: evaluate-conditions-select-hotel | when: condition e is true | provides: hotel selection based on conditions]

## Verification
- Confirm condition e is true
- Verify that conditions a-d are false
- Ensure Yunbo Hotel is selected

## Constraints / Guardrails
- Only applicable when condition e is true and earlier conditions (a-d) are false
- Assumes condition evaluation order is a → b → c → d → e → f

## Output
Yunbo Hotel selected based on condition e being true
