---
name: state-prediction-tk07-h07
description: |
  Skill: Valve Behavior from Trajectory H07 with Reused Comparison Logic
---

### Skill: Valve Behavior from Trajectory H07 with Reused Comparison Logic

**Supported Rules:**
- **V2 (B and C):**
  - If **[reuse skill: valve-comparison-state-evaluator | when: V2 is active | provides: comparison state between B and C]** evaluates to **LOW** (B < C): Decrease A by 1 (if ≥0), increase B by 1, decrease C by 1, leave D unchanged.  
    *Evidence: Steps 1, 2, 5 (A=0 in Step 5 clamped to 0).*
  - If **[reuse skill: valve-comparison-state-evaluator | when: V2 is active | provides: comparison state between B and C]** evaluates to **HIGH** (B > C): Decrease C by 1, leave others unchanged.  
    *Evidence: Step 6 (B=4 > C=3).*
- **V1 (A and B):**
  - If **[reuse skill: valve-comparison-state-evaluator | when: V1 is active | provides: comparison state between A and B]** evaluates to **LOW** (A < B): Decrease B by 1, leave others unchanged.  
    *Evidence: Steps 3, 4.*

**Unresolved Cases:**
- V2 behavior when **[reuse skill: valve-comparison-state-evaluator | when: V2 is active | provides: comparison state between B and C]** evaluates to **EQUAL** (B = C) or V1/V3 behavior in any comparison case (no steps used V3; V1/V2 EQUAL/HIGH cases for V1/V2 untested).

**Excluded Possibilities:**
- Conflicting changes (e.g., V2 with B < C not altering A/B/C as observed) are ruled out by the trajectory.  
- V3’s effects remain unknown due to no usage in this trajectory.

## Workflow
1. When V1 is active:
   a. Use **[reuse skill: valve-comparison-state-evaluator | when: V1 is active | provides: comparison state between A and B]** to determine the state.
   b. If state is LOW (A < B): Decrease B by 1.
2. When V2 is active:
   a. Use **[reuse skill: valve-comparison-state-evaluator | when: V2 is active | provides: comparison state between B and C]** to determine the state.
   b. If state is LOW (B < C): Decrease A by 1 (if ≥0), increase B by 1, decrease C by 1, leave D unchanged.
   c. If state is HIGH (B > C): Decrease C by 1.
3. Clamp all tank levels to ≥0 after applying changes.

## Verification
- Confirm that **[reuse skill: valve-comparison-state-evaluator | when: V1/V2 is active | provides: comparison state]** is called before applying changes.
- Ensure tank level changes align with the evaluator's output (LOW/HIGH) and clamping rules.

## Constraints / Guardrails
- Only applies to V1 and V2 (V3 behavior untested).
- Does not handle EQUAL states for V1/V2.
- Tank levels must be clamped to ≥0 after changes.
