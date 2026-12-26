---
name: state-prediction-q05-h08
description: |
  Skill for Instance Q05 with reusable color-branch rearrangement
---

# State Prediction for Q05 Instance

## Purpose
Apply key-specific queue rearrangement rules for Q05 based on color-branch configurations, delegating common operations to the color-branch-rearrangement base skill.

## When to Use
When executing a key press (K1/K2/K3) in Q05 tasks and the inspected color's cards are in a specific branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press and branch type | provides: branch type and positions]
2. **K2 (Red):**
   - **BOTH_LEFT (both red cards in positions 1–3):** Move the red cards to positions **2** and **4** (preserve order).  
     *Example:* Trajectory H08, step 4: red cards at positions 1 and 3 → moved to 2 and 4.  
   - **BOTH_RIGHT (both red cards in positions 4–6):** Move the red cards to positions **2** and **4** (preserve order).  
     *Example:* Trajectory H08, step 2: red cards at positions 4 and 5 → moved to 2 and 4.  
   - **SPLIT (one red in left, one in right):** Move the **left red** to position **5**, the **right red** to position **3**.  
     *Example:* Trajectory H08, step 1: red cards at positions 2 and 4 → moved to 5 and 3.  
3. **K1 (Blue):**
   - **BOTH_LEFT (both blue cards in positions 1–3):** Move the **second blue card** (position 3) to position **5**.  
     *Example:* Trajectory H08, step 5: blue cards at positions 1 and 3 → second card (position 3) moved to 5.  
   - **BOTH_RIGHT (both blue cards in positions 4–6):** No change to blue cards (untested; no evidence of movement).  
     *Example:* Trajectory H08, step 8: blue cards at positions 5 and 6 → unchanged.  
4. **K3 (Green):**
   - **SPLIT (one green in left, one in right):** Move the **left green** to position **3**, the **right green** to position **1**.  
     *Example:* Trajectory H08, step 6: green cards at positions 2 and 5 → moved to 3 and 1.  
   - **BOTH_LEFT/BOTH_RIGHT:** Insufficient evidence to determine a rule (untested).  

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, with the branch type determined via the color-branch-rearrangement base skill.

## Constraints / Guardrails
- Delegates branch type determination to the color-branch-rearrangement base skill
- Maintains original specific permutation rules for K1, K2, K3
- Unresolved cases remain as per original skill (K1/BOTH_RIGHT, K3/BOTH_LEFT/BOTH_RIGHT)

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type, with the branch type determined via the color-branch-rearrangement base skill
