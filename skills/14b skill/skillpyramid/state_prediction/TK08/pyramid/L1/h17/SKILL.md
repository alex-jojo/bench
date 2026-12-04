---
name: state-prediction-tk08-h17
description: |
  Skill: Valve Behavior Based on Tank Comparisons
---

### Skill: Valve Behavior Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):** If A is **LOW** compared to B, then B decreases by 1 and D increases by 1.  
  - *Evidence:* Trajectory H17 steps 1 and 4 (before: [4,6,8,4] → after: [4,5,8,5]; before: [3,4,8,4] → after: [3,3,8,5]).
- **V3 (C-D):** If C is **HIGH** compared to D, then A decreases by 1 and D decreases by 1.  
  - *Evidence:* Trajectory H17 steps 2 and 5 (before: [4,5,8,5] → after: [3,5,8,4]; before: [3,3,8,5] → after: [2,3,8,4]).
- **V2 (B-C):** If B is **LOW** compared to C, then B decreases by 1.  
  - *Evidence:* Trajectory H17 step 3 (before: [3,5,8,4] → after: [3,4,8,4]).

**Unresolved Cases:**
- No observations for V1 when A is **EQUAL** or **HIGH** compared to B.
- No observations for V2 when B is **EQUAL** or **HIGH** compared to C.
- No observations for V3 when C is **EQUAL** or **LOW** compared to D.

## Workflow
1. Identify the valve to be opened (V1, V2, or V3).
2. [reuse skill: valve-comparison-logic | when: valve opened | provides: comparison state (HIGH, LOW, EQUAL)]
3. Apply the corresponding action based on the comparison state:
   - **V1 (A-B):** 
     - If comparison state is **LOW** (A < B): Decrease B by 1, increase D by 1.
   - **V2 (B-C):** 
     - If comparison state is **LOW** (B < C): Decrease B by 1.
   - **V3 (C-D):** 
     - If comparison state is **HIGH** (C > D): Decrease A by 1, decrease D by 1.
4. Ensure no tank level goes below zero after adjustments.

## Verification
Confirm that:
- The valve-comparison-logic correctly identifies the comparison state before applying actions.
- The tank level changes match the observed rules for the specific valve and comparison state.
- Tank levels are clamped to zero if adjustments would otherwise result in negative values.

## Constraints / Guardrails
- Only applies to the specific comparison states observed in the trajectory.
- Does not handle unobserved scenarios (e.g., V1 when A is EQUAL/HIGH, etc.).
- Assumes valve-comparison-logic is called before any level adjustments.
