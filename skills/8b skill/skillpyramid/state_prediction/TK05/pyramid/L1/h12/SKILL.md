---
name: state-prediction-tk05-h12
description: |
  Applies standardized valve delta rules from shared skill for trajectory H12
---

### Skill: Valve Rule Inference from Trajectory H12

**Supported Rules:**  
- **V1 (A & B):**  
  - **EQUAL or LOW comparison:** Triggered via shared delta rules.  
  - *Unresolved:* HIGH case remains untested.  
- **V2 (B & C):**  
  - **HIGH comparison:** Triggered via shared delta rules.  
  - *Unresolved:* EQUAL/LOW cases lack evidence.  
- **V3 (C & D):**  
  - **LOW comparison:** Triggered via shared delta rules.  
  - *Unresolved:* EQUAL/HIGH cases lack evidence.  

**Observations from H12:**  
- Confirmed **V1's EQUAL/LOW** and **V2's HIGH** rules via direct observation.  
- **V3's LOW** rule validated by fourth step (C=6 → 7, D=8 → 9).  
- All changes apply simultaneously with clamping to 0.  

**Unresolved Cases:**  
- **V1's HIGH**, **V2's EQUAL/LOW**, and **V3's EQUAL/HIGH** cases require further validation.  

[reuse skill: valve-delta-rule-comparison-cases | when: comparison case determined | provides: standardized delta vectors]

## Purpose
Applies pre-defined delta rules from shared skill to infer valve effects in trajectory H12.

## When to Use
When analyzing tank level changes from valve actions in trajectory H12, using standardized delta rules from the shared skill.

## Inputs / Expected Context
- Current water levels in [A, B, C, D] order  
- Valve action (V1, V2, or V3)  
- Comparison result (HIGH, EQUAL, or LOW) between connected tanks  

## Workflow
1. **Determine Comparison Case**: Compare left and right tanks for the valve (A-B for V1, B-C for V2, C-D for V3).  
2. **Trigger Shared Rule**: Use [reuse skill: valve-delta-rule-comparison-cases] to get delta vector based on comparison case.  
3. **Apply Delta**: Update all tanks simultaneously using `max(0, before[i] + delta[i])`.  

## Verification
- Confirm deltas match observed examples (e.g., V1 LOW reduces A by 1 and increases C by 1).  
- Ensure levels are clamped to ≥0 after updates.  

## Constraints / Guardrails
- **Unresolved Cases**: Relies on shared skill's unresolved cases (V1 HIGH, V2 EQUAL/LOW, V3 EQUAL/HIGH).  
- **Consistency**: Uses shared skill's full delta definitions for all comparison cases.  
- **Clamping**: Negative results are set to 0.  

## Output
Updated water levels in [A, B, C, D] order after applying valve delta vectors from shared skill.
