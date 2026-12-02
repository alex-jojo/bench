---
name: HT-ht09-h07
description: |
  Selects Yunbo Hotel for train arrivals using standardized condition evaluation
---

# Yunbo Hotel Selection for Train Arrivals

## Purpose
Selects Yunbo Hotel for trips where the lead guest arrives by train (condition b = true) using the standardized condition evaluation process.

## When to Use
- Lead guest arrives by high-speed train or conventional train (b = true)
- Condition evaluation order (a → b → c) is in effect
- Default logic must be applied when all conditions fail

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option
- [reuse skill: condition-evaluation-order | when: conditions need ordered evaluation | provides: standardized condition-checking process]

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions need ordered evaluation | provides: standardized condition-checking process]
2. If condition b (train arrival) is the first true condition in the ordered evaluation:
   - Select **Yunbo Hotel**
3. If all conditions fail, apply the defined default hotel

## Verification
- Confirm condition evaluation order (a → b → c) is enforced through the shared skill
- Validate that train arrival (b = true) correctly triggers Yunbo Hotel selection
- Ensure no condition overrides another in the sequence

## Constraints / Guardrails
- Must be used with the condition-evaluation-order skill for consistent logic
- Evaluation order cannot be modified without revalidation
- Default logic must be explicitly defined for each use case

## Output
- **Yunbo Hotel** when lead guest arrives by train (b = true) and it is the first true condition
- Default hotel when all conditions (a, b, c) are false
