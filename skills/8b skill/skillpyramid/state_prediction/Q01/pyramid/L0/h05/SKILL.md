---
name: state-prediction-q01-h05
description: |
  Skill: Color-Specific Rearrangement Rules
---

```markdown
## Skill: Color-Specific Rearrangement Rules

### Supported Rules:
- **K1 (Red)**: When both R cards are in the **right half** (positions 4-6), pressing K1 moves the **leftmost R card** to the **right** (increasing its position by 1).  
  - *Example*: In step 2, R cards were at positions 4 (R29) and 6 (R97). Pressing K1 moved R29 to position 5, aligning with this rule.  

- **K2 (Blue)**: When both B cards are **split** (one in each half), pressing K2 **swaps** their positions. When both B cards are in the **left half**, pressing K2 moves the **rightmost B card** to the **right half**.  
  - *Example*: In step 1, B cards were split (positions 3 and 5), and pressing K2 swapped them. In step 4, B cards were in the left half (positions 2 and 3), and pressing K2 moved B23 to position 6.  

- **K3 (Green)**: When both G cards are in the **left half**, pressing K3 moves the **rightmost G card** to the **right half**.  
  - *Example*: In step 3, G cards were at positions 1 (G47) and 2 (G64). Pressing K3 moved G47 to position 6, aligning with this rule.  

### Applicability:
- These rules apply **only when the cards of the assigned color are in the specified positions**.  
- The same key and case (e.g., split, both left) always use the **same rearrangement rule** for the instance.  

### Unresolved Cases:
- **K2 (Blue)**: If both B cards are in the **right half**, the rule is **untested**. The trajectory does not include such a case.  
- **K1 (Red)**: If both R cards are in the **left half**, the rule is **untested**.  
- **K3 (Green)**: If both G cards are in the **right half**, the rule is **untested**.  

### Evidence:
- **Trajectory H05** demonstrates that the rules above enabled the agent to reach the goal within the budget.  
- The terminal reward (1) confirms the rules were sufficient for this instance.  
- Failed episodes (not observed here) could provide additional evidence for untested cases.  
```
