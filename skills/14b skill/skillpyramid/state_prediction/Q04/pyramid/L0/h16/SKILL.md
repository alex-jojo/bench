---
name: state-prediction-q04-h16
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K1 (Red):**  
  - **BOTH_LEFT** (both Red cards in positions 1–3): Swap positions **4 ↔ 5**.  
  - *Evidence:* Step 2 and Step 4 in H16, where K1 caused positions 4 and 5 to swap.  

- **K3 (Blue):**  
  - **SPLIT** (one Blue card in positions 1–3, one in 4–6): Swap positions **4 ↔ 6**.  
  - *Evidence:* Step 3 and Step 6 in H16, where K3 caused positions 4 and 6 to swap regardless of Blue card positions.  

- **K2 (Green):**  
  - **SPLIT** (one Green card in positions 1–3, one in 4–6): Move left Green card to position **6**, right Green card to position **5**.  
  - *Evidence:* Step 1 in H16, where Green cards at positions 3 and 6 were rearranged to 5 and 6.  

**Unresolved Cases:**  
- Rules for **K1 in BOTH_RIGHT**, **K2 in BOTH_LEFT**, and **K3 in BOTH_LEFT/BOTH_RIGHT** are untested in this trajectory.  
- No evidence for K2 in **BOTH_LEFT** or **BOTH_RIGHT**.  

**Applicability:**  
Use the above rules for the observed branches. Other cases remain unverified.  

**Trajectory ID:** H16 (steps 1–6).
