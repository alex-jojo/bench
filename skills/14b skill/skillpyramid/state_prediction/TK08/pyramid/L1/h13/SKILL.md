---
name: state-prediction-tk08-h13
description: |
  Skill: Valve Action Effects from Observed Trajectory H13 (with comparison logic reuse)
---

### Skill: Valve Action Effects from Observed Trajectory H13

**Supported Rules:**

- **V1 (A-B):**  
  - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., Step 2, Step 4).  
  - **EQUAL (A = B):** ` [+1, -1, -1, 0]` (e.g., Step 6).  

- **V2 (B-C):**  
  - **EQUAL (B = C):** `[-1, -1, 0, 0]` (e.g., Step 1).  
  - **LOW (B < C):** `[0, -1, 0, 0]` (e.g., Step 5).  

- **V3 (C-D):**  
  - **EQUAL (C = D):** `[+1, 0, 0, 0]` (e.g., Step 3).  

**Unresolved Cases:**  
- **V1 (HIGH, A > B):** Not tested in this trajectory.  
- **V2 (HIGH, B > C):** Not tested in this trajectory.  
- **V3 (HIGH/LOW, C ≠ D):** Not tested in this trajectory.  

**Observations:**  
- The trajectory confirms fixed changes for tested comparison cases.  
- Unobserved cases (e.g., V1 HIGH, V2 HIGH, V3 imbalance) remain unverified and could differ.  

**Applicability:**  
- Use the supported rules for the observed comparison states.  
- Avoid assuming effects for untested scenarios.  

**Cited Trajectory:**  
- H13 Steps 1–6.

## Purpose
Apply pre-defined water level changes to tanks based on valve action and comparison state, delegating tank comparison to a shared logic module

## When to Use
When executing a valve action (V1, V2, or V3) and the connected tanks' comparison state is known

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. [reuse skill: valve-comparison-logic | when: before opening a valve | provides: comparison state (HIGH/LOW/EQUAL)]
2. Apply the pre-defined change pattern based on the comparison state:
   - For V1 (A-B):
     - LOW: `[0, -1, 0, +1]`
     - EQUAL: ` [+1, -1, -1, 0]`
   - For V2 (B-C):
     - EQUAL: `[-1, -1, 0, 0]`
     - LOW: `[0, -1, 0, 0]`
   - For V3 (C-D):
     - EQUAL: `[+1, 0, 0, 0]`
3. Adjust tank levels according to the pattern, ensuring no negative values

## Verification
Confirm that:
- The reuse reference correctly identifies the comparison state
- The pre-defined change patterns are applied accurately
- Resulting levels are clamped to zero if negative

## Constraints / Guardrails
- Only applies to the specific comparison states documented in the trajectory
- Does not handle untested scenarios (e.g., V1 HIGH, V3 imbalance)
- Depends on accurate comparison state from the shared logic module

## Output
Updated water levels [A, B, C, D] after applying the valve action
