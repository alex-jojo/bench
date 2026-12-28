---
name: state-prediction-q06-h14
description: |
  **Skill Output:**
---

**Skill Output:**

The rearrangement rules for keys K1 and K3 are as follows:  
- **K1 (Green)**: When both Green cards are **SPLIT** (one in each half), the first three cards are **rotated right** (e.g., [A, B, C] → [C, A, B]). This is observed in the first two steps of the trajectory, where the initial queue ["B5","R37","B73","G67","R21","G40"] becomes ["B73","B5","R37","G67","R21","G40"] after K1, then ["R37","B73","B5","G67","R21","G40"] in the next step.  
- **K3 (Red)**: When both Red cards are **SPLIT**, the two Red cards are **moved to the end** of the queue, preserving their relative order. This is seen in steps 3–6, where Red cards (e.g., R37 at position 1 and R21 at 5) are shifted to positions 2/6, 1/5, and 3/5, respectively.  

**Unresolved Cases**:  
- **K2 (Blue)**: No trajectory steps involve K2, so its behavior remains untested.  
- **BOTH_LEFT/BOTH_RIGHT**: No instances of both cards in the same half (positions 1–3 or 4–6) were observed, so these rules cannot be validated.  

**Evidence**:  
- The final goal queue ["G67","B5","G40","R37","B73","R21"] is achieved via K3 actions, confirming the split-to-end rule for Red.  
- K1’s split rule is supported by the rotation of the first three cards in steps 1–2.  

**Conclusion**:  
The rules for K1 and K3 are consistent with the observed steps. Further testing is needed for K2 and cases where cards are in the same half.

# State Prediction Q06 H14  

## Purpose  
Analyze key press effects on card queues using observed patterns for K1 and K3, while delegating general rearrangement logic to a shared skill.  

## When to Use  
When analyzing key press trajectories for K1, K2, or K3 with observed color-specific behaviors.  

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
[reuse skill: card-rearrangement-based-on-branch | when: key press and color branch determined | provides: rearrangement logic]  
Apply the shared rule for card rearrangement based on key color and position cases.  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
