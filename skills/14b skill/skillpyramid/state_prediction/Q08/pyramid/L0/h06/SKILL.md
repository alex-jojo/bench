---
name: state-prediction-q08-h06
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**
- **K3 (Blue) with SPLIT**: When both blue cards are split (one in positions 1–3, one in 4–6), pressing K3 moves the **last card** (position 6) to the front, then shifts the rest right by one.  
  - *Evidence*: Trajectory H06, steps 1–3 (K3 presses).  
  - *Example*:  
    `["B96","G74","G93","B38","R93","R7"]` → `["R7","B96","G74","G93","B38","R93"]` (step 1).  

- **K2 (Red) with BOTH_LEFT**: When both red cards are in positions 1–3, pressing K2 moves the **fourth card** (position 4) to the front, then shifts the first three cards to positions 2–4.  
  - *Evidence*: Trajectory H06, step 4 (K2 press).  
  - *Example*:  
    `["B38","R93","R7","B96","G74","G93"]` → `["B96","B38","R93","R7","G74","G93"]`.  

**Unresolved Cases:**  
- No evidence for K1 (Green) or other branches (e.g., BOTH_RIGHT for K3/K2).  
- No confirmation that these rules apply universally (single example does not prove "always").  

**Applicability:**  
- Use K3 to shift the last card to front when blue cards are split.  
- Use K2 to move position 4 to front when both red cards are in the first half.  

**Caveat:**  
- The observed steps did not reach the goal (reward 0), suggesting additional steps or keys may be required.
