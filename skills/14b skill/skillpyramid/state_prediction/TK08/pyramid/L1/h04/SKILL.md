---
name: state-prediction-tk08-h04
description: |
  Provisional Skill: Valve Action Rules from Trajectory H04 (with comparison logic reuse)
---

# Valve Action Rules from Trajectory H04

## Purpose
Apply specific water level changes based on valve actions using comparison logic from valve-comparison-logic

## When to Use
When executing valve actions (V1, V2, or V3) in the observed scenarios from H04 trajectory

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. **V1 (A vs B):**  
   a. [reuse skill: valve-comparison-logic | when: valve action | provides: comparison state]  
   b. If comparison returns **LOW** (A < B), apply change `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
   c. *Supported by steps 1, 3, 6 of H04.*  

2. **V2 (B vs C):**  
   a. [reuse skill: valve-comparison-logic | when: valve action | provides: comparison state]  
   b. If comparison returns **HIGH** (B > C), apply change `[-1, +1, -1, 0]` (A decreases by 1, B increases by 1, C decreases by 1).  
   c. *Supported by steps 2, 5 of H04.*  

3. **V3 (C vs D):**  
   a. [reuse skill: valve-comparison-logic | when: valve action | provides: comparison state]  
   b. If comparison returns **LOW** (C < D), apply change `[-1, 0, -1, +1]` (A decreases by 1, C decreases by 1, D increases by 1).  
   c. *Supported by step 4 of H04.*  

## Verification
Confirm that:
- V1 applies `[0, -1, 0, +1]` only when A < B (LOW) as determined by valve-comparison-logic
- V2 applies `[-1, +1, -1, 0]` only when B > C (HIGH) as determined by valve-comparison-logic
- V3 applies `[-1, 0, -1, +1]` only when C < D (LOW) as determined by valve-comparison-logic

## Constraints / Guardrails
- Only applies to the observed comparison cases in H04
- No changes applied for unresolved cases (EQUAL or opposite direction)
- Valve-comparison-logic must be executed before any action is taken

## Output
Modified water levels [A, B, C, D] after applying the valve action rule, if applicable
