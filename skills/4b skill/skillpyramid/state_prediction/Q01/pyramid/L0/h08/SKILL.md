---
name: state-prediction-q01-h08
description: |
  **Skill: Color-Swap Rearrangement**
---

**Skill: Color-Swap Rearrangement**  
When pressing a key (K1, K2, K3) for a color (R, B, G):  
- **Split (one card in each half)**: Swap the two cards between the halves (left and right).  
- **BOTH_LEFT (both in positions 1–3)**: Leave the cards unchanged.  
- **BOTH_RIGHT (both in positions 4–6)**: Leave the cards unchanged.  

**Applicability**:  
- **K1 (R)**: Split → swap R cards (e.g., step 1 and 3).  
- **K2 (B)**: Split → swap B cards (step 4).  
- **K3 (G)**: BOTH_RIGHT → no change (step 2).  

**Observed Evidence**:  
- Trajectory H08 uses 4 steps (budget 4) to reach the goal.  
- Split cases (K1, K2) swap cards between halves.  
- BOTH_RIGHT (K3) leaves cards unchanged.  

**Unresolved Cases**:  
- **Split for K3 (G)**: Not tested in this trajectory. Could it swap cards?  
- **BOTH_LEFT for K3 (G)**: Not tested. Could it leave cards as is?  

**Terminal Outcome**:  
- Goal reached via steps 1–4, confirming the skill’s validity in this instance.  

**Cited Trajectory**: H08 (steps 1–4).
