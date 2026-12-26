---
name: state-prediction-tk08-h18
description: |
  Skill: Valve Action Rules from Trajectory H18 using comparison logic
---

# Valve Action Rules from Trajectory H18

## Purpose
Apply specific water level changes based on valve actions and tank comparisons using standardized comparison logic

## When to Use
When executing valve actions (V1, V2, or V3) in the trajectory H18 scenario to modify tank levels based on comparison states

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. [reuse skill: valve-comparison-logic | when: before opening valve | provides: comparison state (HIGH/LOW/EQUAL)]
2. For V1 (A-B comparison):
   - If comparison returns EQUAL: A increases by 1, B decreases by 1, C decreases by 1, D unchanged (Step 1)
   - If comparison returns HIGH: B increases by 1, others unchanged (Steps 2–3)
   - If comparison returns LOW: B decreases by 1, C increases by 1, D increases by 1 (Step 5)
3. For V2 (B-C comparison):
   - If comparison returns HIGH: A decreases by 1, B increases by 1, C decreases by 1, D unchanged (Step 4)
4. For V3 (C-D comparison):
   - If comparison returns LOW: A decreases by 1, D increases by 1, others unchanged (Step 6)

## Verification
Confirm that:
- The comparison state is correctly determined using valve-comparison-logic
- The specific tank level changes match the observed rules for each valve state

## Constraints / Guardrails
- Only applies to the specific tank pairs assigned to each valve
- Changes must be applied simultaneously as per the original rules
- Unobserved cases remain speculative and require additional testing

## Output
Modified water levels [A, B, C, D] after applying the valve action based on comparison state
