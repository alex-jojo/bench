---
name: state-prediction-tk02-h20
description: |
  Skill: Valve Action Effects from Trajectory H20 with shared delta application logic
---

### Skill: Valve Action Effects from Trajectory H20

**Observed Rules:**
1. **V1 (A-B) in EQUAL case**:  
   - Increases **A** by 1 and decreases **D** by 1.  
   - *Evidence*: Steps 1 and 3 (before: [5,5,2,3] → after: [6,5,2,2]; before: [5,5,2,2] → after: [6,5,2,1]).

2. **V2 (B-C) in HIGH case**:  
   - Decreases **A** by 1.  
   - *Evidence*: Steps 2–8 (e.g., before: [6,5,2,2] → after: [5,5,2,2]; before: [5,5,2,1] → after: [4,5,2,1]).

**Unresolved Cases:**  
- No data exists for **V1 in HIGH/LOW** or **V2 in EQUAL/LOW** cases.  
- The effect of V2 on **A** (unrelated to its assigned tanks B/C) is unexplained and may not generalize.  

**Limitations:**  
- These rules are provisional and derived from a single trajectory.  
- Alternative explanations (e.g., unintended side effects or hidden dependencies) remain possible.  
- Delta application for unresolved cases is not covered by the shared `valve-delta-application` skill.  

## Purpose
Apply valve-specific delta vectors to tank levels based on observed rules from trajectory H20, delegating core delta application logic to a shared skill.

## When to Use
When executing valve actions (V1, V2, or V3) with known comparison states (HIGH/EQUAL/LOW) between connected tanks, particularly for the observed cases in trajectory H20.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for the valve and comparison case (from observed rules)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. [reuse skill: valve-delta-application | when: valve action with known comparison state | provides: delta vector application based on tank comparison]
5. For unresolved cases, apply provisional rules from observed data (if available)

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector was applied correctly to all four tanks via the shared skill
- Cross-check with observed rules for unresolved cases

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must be predefined for all comparison cases (shared skill handles this)
- Negative tank levels are not allowed (clamped to zero by shared skill)
- Provisional rules for unresolved cases may not generalize

## Output
Updated water levels [A', B', C', D'] after applying the delta vector via shared logic, with special handling for observed cases
