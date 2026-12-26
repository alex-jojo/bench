---
name: HT-ht12-h06
description: |
  Map condition **a** (meeting before 09:00) to Songting Hotel and delegate evaluation to shared logic.
---

# Map Condition A to Hotel and Use Shared Evaluation

## Purpose
Provide the hotel mapping for condition **a** (meeting starts strictly before 09:00) and delegate the ordered condition evaluation to the shared skill `ht-evaluate-conditions-in-order`.

## When to Use
When the lead guest's first meeting after check-in starts strictly before 09:00, and the task requires selecting the appropriate hotel based on ordered condition checks.

## Inputs / Expected Context
- Observation that **a** is true (meeting at 08:30).
- **e** is true (first visit), **d** is false (arrival at 20:30).
- **b** and **c** are false (flight, two nights).
- The default hotel is not triggered since **a** is true.

## Workflow
1. Define that condition **a** maps to Songting Hotel.
2. [reuse skill: ht-evaluate-conditions-in-order | when: evaluating condition order | provides: hotel selection based on ordered condition checks]
3. Use the shared evaluation logic to ensure **a** takes precedence over other conditions.

## Verification
- Confirm that condition **a** maps to Songting Hotel.
- Validate that the shared evaluation logic correctly prioritizes **a** over other conditions.

## Constraints / Guardrails
- Condition **a** must override other conditions when true.
- The specific hotel mapping for **a** is fixed to Songting Hotel.

## Output
The selected hotel name (Songting Hotel) based on condition **a** and the shared evaluation logic.
