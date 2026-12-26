---
name: state-prediction-q04-h07
description: |
  **Skill for Instance Q04**
---

**Skill for Instance Q04**  
- **K1 (R):**  
  - *BOTH_RIGHT* (both red cards in positions 4–6): Swap positions **1 ↔ 6** (observed in steps 1 and 3).  
- **K3 (B):**  
  - *BOTH_LEFT* (both blue cards in positions 1–3): Swap positions **2 ↔ 3** (step 2).  
  - *SPLIT* (one blue in 1–3, one in 4–6): Swap positions **4 ↔ 6** (steps 5 and 7).  
- **K2 (G):**  
  - *BOTH_LEFT* (both green cards in positions 1–3): Swap positions **2 ↔ 4** (step 4).  
  - *SPLIT* (green cards split): **Unresolved** (no observed pattern in the trajectory; further testing required).  

**Evidence:**  
- Confirmed rules from trajectory H07 (steps 1–7).  
- Terminal reward indicates success via these actions.  
- K2's *SPLIT* case remains untested in this instance.  

**Note:** Apply confirmed rules for K1, K3, and K2's *BOTH_LEFT* branch. Avoid assuming K2's *SPLIT* behavior without additional data.
