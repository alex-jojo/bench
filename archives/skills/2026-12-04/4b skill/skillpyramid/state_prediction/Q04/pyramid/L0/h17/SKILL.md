---
name: state-prediction-q04-h17
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
When a key is pressed, the two cards of its assigned color are **swapped if both are in the same half (BOTH_LEFT or BOTH_RIGHT)**. If the two cards are **split (one in each half)**, the rule depends on the key:  
- **K1 (Red)**: Move the two cards to the **right half** (positions 4–6).  
- **K3 (Blue)**: Move the two cards to the **left half** (positions 1–3).  

**Observations Establish:**  
- **BOTH_LEFT/BOTH_RIGHT**: Swapping the two cards of the color.  
  - Example: K2 (Green) swapped G40 (pos 1) and G69 (pos 3) when both were in the left half.  
- **SPLIT**:  
  - K1 (Red) moved split Red cards to the right half (pos 4 and 6).  
  - K3 (Blue) moved split Blue cards to the left half (pos 1 and 2).  

**Un-tested Possibility:**  
If split cards are swapped to the **middle** (e.g., positions 3 and 5), this would contradict observed outcomes (e.g., K1’s first step).  

**Resolved Cases:**  
- **K1 (Red)**: Split → right half.  
- **K3 (Blue)**: Split → left half.  
- **K2 (Green)**: BOTH_LEFT → swap.  

**Unresolved Cases:**  
- The exact rule for K1/SPLIT (e.g., moving to right half) may vary if the split cards are not adjacent.  
- The effect of pressing K1/K3 on split cards when the queue is not in the initial configuration is untested.  

**Trajectory IDs & Observations:**  
- **H17**: K1 (split Red → right half), K2 (BOTH_LEFT → swap), K3 (BOTH_RIGHT → swap), K3 (split Blue → left half), K1 (split Red → no change), K3 (BOTH_LEFT → swap).  

**Terminal Outcome:**  
Budget exhausted without reaching the goal, indicating the skill does not guarantee success but provides actionable steps.
