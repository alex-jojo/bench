---
name: state-prediction-tk09-h17
description: |
  Skill: Valve Action Effects Based on Tank Comparisons with Reuse
---

### Skill: Valve Action Effects Based on Tank Comparisons with Reuse

**Observed Rules:**
- **V1 (A vs B):** When **A < B (LOW)**, the changes are:  
  - B decreases by 1  
  - C decreases by 1  
  - A and D remain unchanged.  
  *Evidence: Trajectory H17 steps 1, 3, 5.*

- **V2 (B vs C):** When **B > C (HIGH)**, the changes are:  
  - B increases by 1  
  - C decreases by 1  
  - D increases by 1  
  - A remains unchanged.  
  *Evidence: Trajectory H17 step 2.*

- **V3 (C vs D):** When **C < D (LOW)**, the changes are:  
  - A decreases by 1  
  - D increases by 1  
  - B and C remain unchanged.  
  *Evidence: Trajectory H17 step 4.*

**Unresolved Cases:**
- No evidence exists for **EQUAL** comparisons (e.g., A = B, B = C, C = D) or **HIGH** comparisons for V1 (A > B) or V2 (B < C). These remain untested and could yield different outcomes.  
- The trajectory does not confirm whether changes are deterministic for all comparison cases. Alternative explanations for unobserved scenarios are preserved.  

**Applicability:**  
This skill applies to the observed comparison cases in the given trajectory. Future tasks should verify untested scenarios (e.g., EQUAL or reversed comparisons) to refine the rules.

## Workflow
1. Identify the tanks assigned to the opened valve:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. Compare the levels of the assigned tanks using [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: tank comparison and effect application]
3. Pass the predefined effect rules for the valve and comparison state to the reused skill:
   - For V1 (A vs B): 
     - LOW: [B-1, C-1, A-0, D-0]
   - For V2 (B vs C):
     - HIGH: [B+1, C-1, D+1, A-0]
   - For V3 (C vs D):
     - LOW: [A-1, D+1, B-0, C-0]
4. Return the updated water levels [A, B, C, D] from the reused skill

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes from the reused skill
- Verify no tank level is negative after clamping
