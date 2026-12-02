---
name: state-prediction-q01-h14
description: |
  Skill: Rearrangement Rules for Key Presses Based on Color Positioning
---

### Skill: Rearrangement Rules for Key Presses Based on Color Positioning

**Supported Rules:**  
- **K1 (Red):** When the two red cards are in a **split** configuration (one in each half), **swap** their positions.  
- **K2 (Blue):** When the two blue cards are in a **split** configuration, **swap** their positions.  
- **K3 (Green):** When the two green cards are in a **split** configuration, **move the right card to the end of the queue**.  

**Applicability:**  
These rules are derived from the observed steps in trajectory **H14**, where the key presses resulted in consistent rearrangements for split configurations. For example:  
- **K3 (G)**: Initial split (positions 1 and 4) → moved right G (position 4) to end (position 6).  
- **K2 (B)**: Split (positions 2 and 5) → swapped B cards.  
- **K1 (R)**: Split (positions 3 and 4) → swapped R cards.  

**Unresolved Cases:**  
- The rule for **K3** in other cases (e.g., both cards in left/right halves) is not observed here.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but individual steps (e.g., swapping B cards in step 2) were correct.  

**Caveats:**  
- A single example (H14) cannot confirm these rules are universal. Other scenarios may involve different rearrangement logic.  
- The rules assume the same key and case (e.g., split) always use the same behavior, as per the problem statement.  

**Citation:** Trajectory **H14** demonstrates these rules in action.
