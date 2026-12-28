---
name: state-prediction-q03-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules for key presses in the given trajectory are:  
- **K2 (Red)**: When both red cards are in the **BOTH_LEFT** case (positions 1–3), swap their positions.  
- **K1 (Green)**: When green cards are **SPLIT** (one in each half), move the **left green card to the front** and the **right green card to position 5**.  
- **K3 (Blue)**: When both blue cards are in the **BOTH_LEFT** case, move the **right blue card to position 5** (right half), while the left blue card remains in the left half.  

**Unresolved Cases:**  
- Rules for **K1 (Green)** in **BOTH_LEFT** or **BOTH_RIGHT** cases.  
- Rules for **K3 (Blue)** in **BOTH_RIGHT** or **SPLIT** cases.  
- Rules for **K1 (Green)** in **BOTH_RIGHT** cases.  

**Evidence:**  
- Trajectory H03 confirms K2 swaps red cards in BOTH_LEFT.  
- Trajectory steps show K1 moves green cards in SPLIT to front and position 5.  
- K3 moves right blue card to position 5 in BOTH_LEFT.  

**Terminal Outcome:**  
The sequence of key presses (K3, K1, K1, K2) achieved the goal state, confirming the rules apply correctly in this instance.  

**Note:** Single examples cannot establish universal rules, so unresolved cases remain untested.
