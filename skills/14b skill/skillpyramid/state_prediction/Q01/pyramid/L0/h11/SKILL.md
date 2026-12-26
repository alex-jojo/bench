---
name: state-prediction-q01-h11
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Key Rules Identified:**

1. **K1 (R - Red):**
   - **BOTH_LEFT:** Swap the two R cards.  
     *Evidence:* Steps 3 and 5 (both R cards in positions 1–3; swapped positions after K1 press).  
   - **SPLIT:** Move the right R card to the front (position 1).  
     *Evidence:* Step 2 (R47 moved from position 5 to 1, R43 shifted to position 3).  
   - **BOTH_RIGHT:** Untested.  

2. **K2 (B - Blue):**
   - **SPLIT:** Swap the two B cards.  
     *Evidence:* Step 1 (B90 and B3 swapped between positions 3 and 6).  
   - **BOTH_LEFT/BOTH_RIGHT:** Untested.  

3. **K3 (G - Green):**
   - **SPLIT:** Move the right G card to the end (position 6).  
     *Evidence:* Step 4 (G65 moved from position 5 to 6).  
   - **BOTH_LEFT/BOTH_RIGHT:** Untested.  

**Unresolved Cases:**  
- No observations for K1 in **BOTH_RIGHT** or K2/K3 in **BOTH_LEFT/BOTH_RIGHT**.  
- The trajectory did not reach the goal, but individual steps align with the above rules.  

**Application:**  
Use the above rules for key presses, but avoid assuming behavior for untested cases (e.g., K1 with both R cards in positions 4–6).  

**Trajectory Reference:**  
- *H11* (Steps 1–5).
