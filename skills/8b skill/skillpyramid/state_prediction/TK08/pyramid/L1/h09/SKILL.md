---
name: state-prediction-tk08-h09
description: |
  Applies valve delta rules using shared delta vectors for specific comparison cases
---

### Skill: Valve Delta Rules with Shared Vector Reuse

**Purpose**  
Applies predefined delta vectors to tank levels based on valve actions and comparison cases, delegating delta logic to a shared skill.

**When to Use**  
- When predicting water level changes after opening V1, V2, or V3 with known comparison cases between connected tanks.

**Inputs / Expected Context**  
- Current water levels [A, B, C, D]  
- Specified valve action (V1/V2/V3)  
- Pre-action comparison case (LOW/EQUAL/HIGH) between connected tanks  

**Workflow**  
1. Identify the valve and comparison case from the input.  
2. Trigger the appropriate delta vector from the shared skill:  
   - [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: delta vector]  
   - [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 LOW | provides: delta vector]  
   - [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: delta vector]  
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])  
4. Clamp all values to ≥0.  

**Verification**  
- Confirm results match examples like:  
  - V1 HIGH: `[7,4,3,6]` → `[7,5,3,6]`  
  - V2 LOW: `[5,8,2,9]` → `[5,7,2,9]`  
  - V3 LOW: `[4,8,1,10]` → `[3,8,0,11]`  

**Constraints / Guardrails**  
- Only supports specified comparison cases (V1 HIGH, V2 LOW, V3 LOW).  
- Delta vectors affect all four tanks, even non-connected ones.  
- Unobserved cases (e.g., V1 EQUAL) are not supported.  

**Caveats**  
- The shared skill's delta logic may produce non-local effects (e.g., V3 LOW modifies A).  
- No examples exist for V1 LOW, V2 HIGH, or V3 HIGH.  

**Output**  
- Updated water levels [A, B, C, D] after applying the valve's delta vector.
