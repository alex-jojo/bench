---
name: state-prediction-tk07-h16
description: |
  Provisional Skill for Valve Actions with Reused Comparison Logic
---

### Provisional Skill for Valve Actions with Reused Comparison Logic

**Observed Rules:**
1. **V1 (A-B)**: When the comparison state is **LOW** (A < B), opening V1 decreases B by 1.  
   - *Evidence*: Steps 2 and 3 (trajectory H16) show B reduced by 1 each time A was lower than B.  
   - *Comparison Logic*: [reuse skill: valve-comparison-state-evaluator | when: V1 action | provides: comparison state between A and B]

2. **V2 (B-C)**:  
   - **HIGH (B > C)**: Opening V2 decreases C by 1.  
     - *Evidence*: Step 1 (H16) reduced C from 8 → 7.  
   - **EQUAL (B = C)**: Opening V2 decreases A by 1 and increases D by 1.  
     - *Evidence*: Step 4 (H16) reduced A from 6 → 5 and increased D from 9 → 10.  
   - *Comparison Logic*: [reuse skill: valve-comparison-state-evaluator | when: V2 action | provides: comparison state between B and C]

**Untested Possibilities**:  
- V1 behavior when A = B or A > B.  
- V2 behavior when B < C (LOW).  
- V3 effects (no trajectory data).  

**Unresolved Cases**:  
- The observed rules do not guarantee reaching the goal [6,8,5,9] (H16’s final state was [5,7,7,10]).  
- No evidence supports or rules out other valve interactions (e.g., V3).  

**Applicability**:  
- Use the observed rules for V1 (A-B LOW) and V2 (HIGH/EQUAL) in future tasks.  
- Avoid assuming valve behavior for untested conditions (e.g., V2 in LOW, V3).  

**Trajectory ID**: H16 (steps 1–4).

## Workflow
1. [reuse skill: valve-comparison-state-evaluator | when: valve action specified | provides: comparison state for assigned tanks]
2. For V1 (A-B):
   - If comparison state is **LOW**, decrease B by 1.
3. For V2 (B-C):
   - If comparison state is **HIGH**, decrease C by 1.
   - If comparison state is **EQUAL**, decrease A by 1 and increase D by 1.

## Verification
- Confirm reuse of [valve-comparison-state-evaluator] for comparison state evaluation
- Validate tank level changes match observed rules for V1 (LOW) and V2 (HIGH/EQUAL)

## Constraints / Guardrails
- Only applies to V1 (A-B) and V2 (B-C) based on tested evidence
- Does not handle V3 or untested valve states (e.g., V2 in LOW)
