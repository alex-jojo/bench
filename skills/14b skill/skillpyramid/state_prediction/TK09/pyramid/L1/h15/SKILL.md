---
name: state-prediction-tk09-h15
description: |
  Skill: Valve Action Effects Based on Observations (Delegates to Shared Logic)
---

### Skill: Valve Action Effects Based on Observations

**Observed Rules:**
- **V1 (A & B):**  
  - A < B (LOW): A: 0, B: -1, C: -1, D: 0  
- **V2 (B & C):**  
  - B > C (HIGH): A: 0, B: +1, C: -1, D: +1  
- **V3 (C & D):**  
  - C < D (LOW): A: -1, B: 0, C: 0, D: +1  

**Unresolved Cases:**  
- No evidence for other comparison states (EQUAL, HIGH/LOW reversals).

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: tank level changes based on comparison]
2. Pass the predefined effect rules for the opened valve and comparison state (from observed rules in H15) to the reused skill.
3. Return the updated water levels [A, B, C, D] from the reused skill's output.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for the valve and comparison state (from observed rules in H15)

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules must be explicitly defined for each valve and comparison state
- Unresolved cases remain untested and should be treated as undefined behavior

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes based on H15's observed rules
- Verify no tank level is negative after clamping
