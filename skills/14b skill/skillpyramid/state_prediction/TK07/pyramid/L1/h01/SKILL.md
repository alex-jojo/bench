---
name: state-prediction-tk07-h01
description: |
  Provisional Skill for Valve Actions with Comparison Delegation
---

### Provisional Skill for Valve Actions with Comparison Delegation

**Observed Rules from Trajectory H01:**

1. **V1 (A-B comparison):**
   - **HIGH (A > B):** Decrease B by 1, increase C by 1.  
     *Evidence:* Step 3: [8,7,8,10] → [8,6,9,10] (A=8 > B=7).
   - **EQUAL (A = B):** Increase A and B by 1, decrease D by 1.  
     *Evidence:* Step 5: [7,7,8,10] → [8,8,8,9] (A=7 = B=7).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** Decrease A by 1, increase D by 1.  
     *Evidence:* Step 1: [9,8,8,9] → [8,8,8,10] (B=8 = C=8).
   - **LOW (B < C):** Decrease A by 1, increase B by 1, decrease C by 1.  
     *Evidence:* Step 4: [8,6,9,10] → [7,7,8,10] (B=6 < C=9).

3. **V3 (C-D comparison):**
   - **LOW (C < D):** Decrease B by 1.  
     *Evidence:* Step 2: [8,8,8,10] → [8,7,8,10] (C=8 < D=10).

**Unresolved Cases:**
- **V1 (LOW case):** No observation for A < B.
- **V2 (HIGH case):** No observation for B > C.
- **V3 (EQUAL/HIGH cases):** No observations for C = D or C > D.

**Applicability:**
- [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: comparison state (HIGH/EQUAL/LOW)] to determine the comparison state for the specified valve.
- Apply observed rules for the specific comparison states in the trajectory.  
- Avoid assuming rules for untested comparison states (e.g., V1 LOW, V2 HIGH, V3 EQUAL/HIGH).  
- Adjust levels to zero if negative.  

**Trajectory ID:** H01  
**Key Evidence:** Steps 1–5 confirm the observed rules. Unobserved cases remain hypotheses.

## Purpose
Predict resulting tank levels after applying a valve action based on observed rules and comparison state evaluation.

## When to Use
When simulating the effect of a single valve action (V1, V2, or V3) on tank levels, using observed rules from trajectory H01.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: comparison state (HIGH/EQUAL/LOW)] to determine the comparison state for the specified valve.
2. Based on the comparison state and valve type, apply the following rules:
   - **V1 (A-B comparison):**
     - If HIGH (A > B): Decrease B by 1, increase C by 1.
     - If EQUAL (A = B): Increase A and B by 1, decrease D by 1.
   - **V2 (B-C comparison):**
     - If EQUAL (B = C): Decrease A by 1, increase D by 1.
     - If LOW (B < C): Decrease A by 1, increase B by 1, decrease C by 1.
   - **V3 (C-D comparison):**
     - If LOW (C < D): Decrease B by 1.
3. Clamp any resulting tank level below zero to zero.

## Verification
- Confirm the comparison state was evaluated using the [valve-comparison-state-evaluator] skill.
- Validate that the applied rule matches the observed comparison state and valve type.
- Ensure negative levels are clamped to zero.

## Constraints / Guardrails
- Only valid for single-valve actions (V1, V2, or V3) with no concurrent valve operations.
- Rules for unobserved comparison states (e.g., V1 LOW) are not assumed and must be explicitly defined.
- Does not handle multiple valve actions in sequence.

## Output
Final water levels in tanks A, B, C, D after applying the valve action and clamping negative values to zero.
