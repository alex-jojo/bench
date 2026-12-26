---
name: state-prediction-q02-h09
description: |
  Skill: Color-Split Rearrangement Rules for Key Presses
---

### Skill: Color-Split Rearrangement Rules for Key Presses

**Supported Rules:**
- **K1 (B)**: When the two B cards are split (one in left half, one in right half), pressing K1 moves the **right B card to the left half**.  
- **K2 (G)**: When the two G cards are split, pressing K2 moves the **left G card to the right half**.  
- **K3 (R)**: When the two R cards are split, pressing K3 moves the **right R card to the right half**.  

**Applicability:**
- These rules apply to the observed split cases in trajectory **H09**.  
- The rules are derived from the specific transitions in the trajectory, where the split configuration of the color cards directly influenced the rearrangement.  

**Unresolved Cases:**
- **Both cards in the same half**: The effect of pressing a key when both cards of its color are in the left (BOTH_LEFT) or right (BOTH_RIGHT) half is **untested** in this instance.  
- **Split cases with other configurations**: The rules assume the split is between left and right halves (positions 1–3 vs. 4–6). Other split scenarios (e.g., overlapping positions) are not addressed.  

**Evidence:**
- **H09 Step 1**: K2 (G) split (positions 3 and 5) → left G (position 3) moved to right half (position 6).  
- **H09 Step 2**: K1 (B) split (positions 2 and 4) → right B (position 4) moved to left half (position 1).  
- **H09 Step 3**: K3 (R) split (positions 2 and 4) → right R (position 4) moved to right half (position 6).  

**Note**: These rules are specific to the observed behavior in H09 and may not generalize to all possible configurations.
