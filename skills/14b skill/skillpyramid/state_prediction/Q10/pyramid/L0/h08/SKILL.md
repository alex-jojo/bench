---
name: state-prediction-q10-h08
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Observed Rules:**
- **K1 (G):** When both G cards are in the **left half** (positions 1–3), pressing K1 moves them to **positions 2 and 4** (e.g., step 4: `["G94", "R20", "G83", ...]` → `["B95", "G94", "R20", "G83", ...]`).  
- **K2 (B):** When B cards are **split** (one in left, one in right), pressing K2 moves the **left B to position 2** and the **right B to position 5** (e.g., step 2: `["B95", "R97", ...]` → `["B95", "R20", ...]` in step 5).  
- **K3 (R):** When R cards are **split**, pressing K3 swaps their positions (e.g., step 1: `["R20", "R97"]` in positions 4–6 → `["R97", "R20"]` in positions 2–4).

**Applicability:**  
Use K1, K2, or K3 based on the **inspection color** and the **distribution** of their respective colors (BOTH_LEFT, BOTH_RIGHT, SPLIT). For example:  
- If G cards are split, K1 may not be effective (untested in this trajectory).  
- If B cards are both in the right half, K2’s effect is untested (no such case in H08).

**Unresolved Cases:**  
- No evidence for K1 when G cards are **BOTH_RIGHT** or **SPLIT**.  
- No evidence for K2 when B cards are **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for K3 when R cards are **BOTH_LEFT** or **BOTH_RIGHT**.

**Trajectory Evidence:**  
- **H08** confirms K1 (G) for BOTH_LEFT, K2 (B) for SPLIT, and K3 (R) for SPLIT.  
- The terminal reward indicates the sequence of key presses successfully reached the goal.  

**Action Plan:**  
In future tasks, prioritize pressing keys when their inspected color is **split** (to move cards toward the goal) or **BOTH_LEFT** (for K1). Avoid pressing keys when their color is **BOTH_RIGHT** (untested).
