

### Skill for Q06

**Key Actions and Rules:**

- **K1 (Green):**  
  - **BOTH_LEFT (positions 1-3):** Swap positions 1 and 3.  
  - **BOTH_RIGHT (positions 4-6):** Swap positions 4 and 6.  
  - **SPLIT (one in 1-3, one in 4-6):** Swap positions 1 and 4.  

- **K2 (Blue):**  
  - **BOTH_LEFT (positions 1-3):** Swap positions 1 and 3.  
  - **BOTH_RIGHT (positions 4-6):** Swap positions 4 and 6.  
  - **SPLIT (one in 1-3, one in 4-6):** Swap positions 2 and 5.  

- **K3 (Red):**  
  - **BOTH_LEFT (positions 1-3):** Swap positions 1 and 3.  
  - **BOTH_RIGHT (positions 4-6):** Swap positions 4 and 6.  
  - **SPLIT (one in 1-3, one in 4-6):** Swap positions 1 and 6.  

**Examples Supporting the Rules:**  
- **H01 (K2, SPLIT):** Blue cards at positions 3 and 4 → Swap positions 2 and 5 (B16 and R98).  
- **H03 (K1, BOTH_RIGHT):** Green cards at positions 5 and 6 → Swap positions 4 and 6 (R53 and G94).  
- **H07 (K3, SPLIT):** Red cards at positions 3 and 5 → Swap positions 1 and 6 (G95 and R29).  

**Unresolved Cases:**  
- **H02 (K2, SPLIT):** Multiple swaps occurred without clear alignment to the proposed rule.  
- **H18 (K3, SPLIT):** No consistent pattern observed for red card positions.  

**Applicability:**  
These rules apply when the two cards of the key’s color are in the same half (BOTH_LEFT or BOTH_RIGHT) or split. The key’s action depends on the case and the positions of its color cards.  

**Note:** Some trajectories (e.g., H02, H18) show behavior that may require additional refinements or exceptions.