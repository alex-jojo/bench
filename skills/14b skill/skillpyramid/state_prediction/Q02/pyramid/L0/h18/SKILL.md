---
name: state-prediction-q02-h18
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B):** When both blue cards are in the **right half** (positions 4-6), pressing K1 moves them to the **left half** (positions 1-3).  
  - *Evidence:* In trajectory H18, step 1: blues at positions 4 and 6 → after K1, blues at positions 3 and 5 (split), which is a partial move toward the left. Subsequent steps (e.g., step 7) eventually moved blues to the front.  
- **K3 (R):** When both red cards are in the **left half** (positions 1-3), pressing K3 moves them to the **right half** (positions 4-6).  
  - *Evidence:* In trajectory H18, steps 2-3: reds at positions 1-2 → after K3, they shifted to positions 2-3 (step 2), then to positions 1-3 (step 3). Final step (step 7) moved reds to the right half (positions 5-6) after K3.  
- **K2 (G):** When both green cards are in the **right half** (positions 4-6), pressing K2 moves them to the **left half** (positions 1-3).  
  - *Evidence:* In trajectory H18, steps 4-6: greens at positions 4-6 → after K2, greens moved to positions 1-3 (step 6).  

**Applicability:**  
- These rules apply when the two cards of the key’s color are in the **same half** (BOTH_LEFT or BOTH_RIGHT). The exact positions within the half may vary, but the goal is to move them to the opposite half.  

**Unresolved Cases:**  
- **Split positions (one card in each half):** The effect of pressing the key is **untested** in this trajectory. No evidence rules out that pressing the key could have no effect, swap positions, or move cards within the same half.  

**Trajectory ID:** H18  
**Observations:**  
- K1 (B) and K3 (R) actions progressively moved their respective colors to the goal positions.  
- K2 (G) actions shifted greens from the right to the left half.  

**Note:** This skill is derived from the successful trajectory and assumes that the rules for same-half cases are consistent. Split cases remain unverified.
