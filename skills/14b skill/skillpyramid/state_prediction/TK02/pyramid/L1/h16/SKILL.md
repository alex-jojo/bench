---
name: state-prediction-tk02-h16
description: |
  Skill: Valve Action Effects from Trajectory H16 using shared delta application
---

### Skill: Valve Action Effects from Trajectory H16

**Observed Rules:**
1. **V3 (C-D comparison):** When C < D (LOW), opening V3 decreases **A** and **C** by 1, leaving B and D unchanged.  
   - *Evidence:* Trajectory H16 steps 1 and 3 (before: [2,8,7,11] → [1,8,6,11]; before: [2,8,6,11] → [1,8,5,11]).

2. **V1 (A-B comparison):** When A < B (LOW), opening V1 increases **A** by 1, leaving B, C, D unchanged.  
   - *Evidence:* Trajectory H16 step 2 (before: [1,8,6,11] → [2,8,6,11]).

3. **V2 (B-C comparison):** When B > C (HIGH), opening V2 decreases **A** by 1, leaving B, C, D unchanged.  
   - *Evidence:* Trajectory H16 step 4 (before: [1,8,5,11] → [0,8,5,11]).

**Unresolved Cases:**  
- No evidence for other comparison cases (e.g., EQUAL, or opposite comparisons for these valves).  
- No data on how other valves (e.g., V2 in LOW or V3 in HIGH) behave.  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in H16. Other scenarios require further testing.

## Purpose
Apply valve-specific delta vectors to tank levels based on observed comparison states from Trajectory H16, delegating core delta application to a shared mechanism.

## When to Use
When executing valve actions (V1, V2, V3) in the context of Trajectory H16, where predefined delta rules are known for specific comparison cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for the valve and comparison case (from Trajectory H16)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Map the valve and comparison case to a predefined delta vector using Trajectory H16 rules
5. [reuse skill: valve-delta-application | when: valve action and comparison state | provides: applying delta vector]
6. Return the updated water levels from the shared skill

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector from Trajectory H16 was mapped correctly
- Ensure the shared skill was called with the correct delta vector
- Validate the updated levels include clamped negatives (if any)

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must be predefined for observed comparison cases (from Trajectory H16)
- Negative tank levels are not allowed (explicitly clamped to zero via shared skill)

## Output
Updated water levels [A', B', C', D'] after applying the delta vector and clamping negatives
