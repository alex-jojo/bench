---
name: state-prediction-q03-h05
description: |
  **Skill for Instance Q03:**
---

**Skill for Instance Q03:**

- **K1 (G):**  
  - *When branch is SPLIT (one G in positions 1–3, one in 4–6):* Swap positions 1 and 3.  
  - *Evidence:* Trajectory H05, steps 2 and 4.  

- **K3 (B):**  
  - *When branch is SPLIT (one B in positions 1–3, one in 4–6):* Move the left B (in positions 1–3) to the end of the queue.  
  - *Evidence:* Trajectory H05, step 3.  

- **K2 (R):**  
  - *Unresolved:* Only observed in step 1 (BOTH_LEFT branch). The action caused position 1 to swap with position 6 (R76 → G22), but this is not confirmed as a general rule due to limited data.  

**Unresolved Cases:**  
- K2’s behavior for other branches (e.g., BOTH_RIGHT) or under different configurations is untested.  
- No evidence for K2’s rule beyond the single observed step.  

**Applicability:**  
Use the confirmed rules for K1 and K3 when their respective colors are SPLIT. Avoid assuming K2’s behavior unless further evidence is available.

# State Prediction for Instance Q03

## Purpose
Apply specific permutation rules for key presses (K1, K2, K3) based on the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) determined for the inspected color.

## When to Use
After determining the branch for the inspected color using [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification], when applying permutation rules for K1, K3, or K2.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).
- The branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color, obtained from the shared inspection skill.

## Workflow
1. **Reuse inspection logic:**  
   [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]  
   This step identifies the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color based on the current queue state.

2. **Apply key-specific permutation rules:**  
   - **For K1 (G):**  
     - If branch is SPLIT: Swap positions 1 and 3.  
   - **For K3 (B):**  
     - If branch is SPLIT: Move the left B (in positions 1–3) to the end of the queue.  
   - **For K2 (R):**  
     - If branch is BOTH_LEFT: Swap positions 1 and 6 (observed in step 1 of trajectory H05, but unconfirmed as a general rule).  

## Verification
- Confirm that the branch classification matches the positions of the two cards of the inspected color (validated by the shared inspection skill).
- Ensure that the permutation rules for K1 and K3 are applied correctly when their respective branches are SPLIT.
- Note that K2’s rule is unconfirmed and should only be used with caution based on limited evidence.

## Constraints / Guardrails
- This skill assumes the branch classification is already determined by the shared inspection skill.
- K2’s behavior for branches other than BOTH_LEFT is untested and should not be assumed.
- If both cards of the inspected color are not present in the queue, the branch classification is unresolved, and this skill cannot proceed.

## Output
- The resulting queue state after applying the key-specific permutation rule based on the branch classification.
