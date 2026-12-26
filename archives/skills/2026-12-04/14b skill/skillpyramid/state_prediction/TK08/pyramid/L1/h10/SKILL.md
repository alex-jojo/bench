---
name: state-prediction-tk08-h10
description: |
  Skill: Valve Behavior from Trajectory H10 with comparison logic reuse
---

# Valve Behavior from Trajectory H10

## Purpose
Apply specific water level changes based on valve actions (V2 and V3) while reusing standardized tank comparison logic

## When to Use
When executing valve actions in trajectory H10 where tank comparisons determine the behavior of V2 (B & C) and V3 (C & D)

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V2 or V3) to be opened
- [reuse skill: valve-comparison-logic | when: before opening valve | provides: comparison state of connected tanks]

## Workflow
1. For V2 (B & C):
   a. Use [reuse skill: valve-comparison-logic | when: comparing B vs C | provides: comparison state]
   b. If comparison state is EQUAL:
      - Decrease A and B by 1
   c. If comparison state is LOW:
      - Decrease B by 1

2. For V3 (C & D):
   a. Use [reuse skill: valve-comparison-logic | when: comparing C vs D | provides: comparison state]
   b. If comparison state is HIGH:
      - Apply changes based on observed patterns (note: inconsistent results observed in trajectory)
      - Possible changes include: Decrease D by 1 or Decrease A and D by 1

## Verification
Confirm that:
- V2 EQUAL case correctly decreases A and B by 1
- V2 LOW case correctly decreases B by 1
- V3 HIGH case applies one of the observed change patterns (note unresolved ambiguity)

## Constraints / Guardrails
- V1 (A & B) behavior remains untested in this trajectory
- V3 HIGH case has unresolved inconsistencies requiring further validation
- Comparison logic for all valves is now handled by the valve-comparison-logic skill

## Output
Updated water levels [A, B, C, D] after applying valve action rules
