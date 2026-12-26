---
name: state-prediction-tk08-h14
description: |
  Provisional Skill for Valve Actions in Trajectory H14 with Reused Comparison Logic
---

# Provisional Skill for Valve Actions in Trajectory H14

## Purpose
Apply specific tank-level changes based on valve actions and comparison states, using a shared comparison logic module

## When to Use
When executing valve actions (V1, V2, or V3) in trajectory H14, after determining the comparison state between connected tanks

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened
- Precomputed comparison state (HIGH, LOW, EQUAL) from valve-comparison-logic

## Workflow
1. **For V2 (B vs. C):**
   - [reuse skill: valve-comparison-logic | when: valve is V2 | provides: comparison state of B vs C]
   - If comparison state is HIGH (B > C):
     - A decreases by 1, B increases by 1, C decreases by 1
   - If comparison state is LOW (B < C):
     - *Untested possibility*
   - If comparison state is EQUAL (B = C):
     - *No change per observed patterns*

2. **For V3 (C vs. D):**
   - [reuse skill: valve-comparison-logic | when: valve is V3 | provides: comparison state of C vs D]
   - If comparison state is LOW (C < D):
     - A decreases by 1, C decreases by 1, D increases by 1
   - If comparison state is HIGH (C > D):
     - *Untested possibility*
   - If comparison state is EQUAL (C = D):
     - *No change per observed patterns*

3. **For V1 (A vs. B):**
   - [reuse skill: valve-comparison-logic | when: valve is V1 | provides: comparison state of A vs B]
   - If comparison state is LOW (A < B):
     - B decreases by 1, D increases by 1 (A remains unchanged)
   - If comparison state is HIGH (A > B):
     - *Untested possibility*
   - If comparison state is EQUAL (A = B):
     - *No change per observed patterns*

## Verification
Confirm that:
- The correct comparison state is obtained via valve-comparison-logic
- Tank-level changes match the rules for observed comparison states
- Unresolved cases (EQUAL, reverse comparisons) are explicitly noted

## Constraints / Guardrails
- Only applies to trajectory H14 patterns
- Does not handle unobserved scenarios (EQUAL comparisons, reverse comparisons)
- Requires precomputed comparison state from valve-comparison-logic

## Output
Updated water levels [A, B, C, D] after applying valve action rules
