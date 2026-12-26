---
name: HT-ht05-h14
description: |
  Applies train-arrival-hechuan skill for hotel selection when lead guest arrives by train
---

# HT-HT05-H14 Hotel Selection

## Purpose
Uses shared train-arrival-hechuan skill to select Hechuan Hotel for train arrivals, following condition prioritization rules

## When to Use
When the lead guest's final intercity leg is a train (condition b is true), following shared condition prioritization rules

## Inputs / Expected Context
- Condition b: True (train arrival)
- Other conditions (a, c, d, e, f) may be true or false
- Reuse reference to train-arrival-hechuan skill

## Workflow
1. Evaluate conditions a, b, c, d, e, f in order
2. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]
3. If condition b is false, delegate to next applicable condition
4. If no conditions are true, use default hotel selection

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)
- Verify the selected hotel matches Hechuan Hotel in the itinerary
- Check that the reuse reference correctly delegates to train-arrival-hechuan when condition b is true

## Constraints / Guardrails
- Only applies when condition b is true
- Takes precedence over other conditions (a, c, d, e, f) when applicable
- Does not conflict with other conditions that may also be true
- Requires proper configuration of the train-arrival-hechuan skill

## Output
Hechuan Hotel (specifically for train arrivals via reusable condition rule)
