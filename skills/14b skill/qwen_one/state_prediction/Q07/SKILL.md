

### Skill for Instance Q07

**Supported Rules:**
- **K1 (Blue):**  
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K1 swaps them to positions 2 and 4.  
  - **SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K1 moves the left card to the next position (e.g., position 2→3, 3→4) and the right card to the next position (e.g., position 4→5, 5→6).  
  - **BOTH_RIGHT**: Not observed in training data.  

- **K2 (Red):**  
  - **SPLIT**: When red cards are split, pressing K2 moves the left card to the next position (e.g., 2→3, 4→5) and the right card to the next position (e.g., 4→5, 5→6).  
  - **BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K2 swaps them to positions 5 and 3.  
  - **BOTH_LEFT**: Not observed in training data.  

- **K3 (Green):**  
  - **BOTH_LEFT**: When both green cards are in positions 1–3, pressing K3 swaps them to positions 1 and 2.  
  - **SPLIT**: When green cards are split, pressing K3 moves the left card to the next position (e.g., 2→3, 3→4) and the right card to the next position (e.g., 4→5, 5→6).  
  - **BOTH_RIGHT**: Not observed in training data.  

**Applicability:**  
- These rules apply to the observed cases in trajectories like **H01** (K1, BOTH_LEFT), **H02** (K2, SPLIT), and **H09** (K3, SPLIT).  
- **Unresolved Cases**:  
  - K1 and K2 behavior for **BOTH_RIGHT** and **BOTH_LEFT** (respectively) are not confirmed due to lack of training data.  
  - K3's **BOTH_RIGHT** behavior is untested.  

**Counterexamples:**  
- **H05** (K1, SPLIT) and **H02** (K2, SPLIT) support the SPLIT rule.  
- **H02** (K3, BOTH_LEFT) shows green cards moving to positions 1 and 2, aligning with the rule.  

**Conclusion:**  
Use these rules to prioritize moving target cards into the correct half (left/right) and apply the corresponding key press based on their positions. Unresolved cases require further data.