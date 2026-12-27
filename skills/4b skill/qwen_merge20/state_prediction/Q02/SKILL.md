

# Key Press Rearrangement Skill for Queue Instance Q02

## Application Procedure

1. **Identify the key pressed** (K1, K2, or K3) and its assigned color (B, G, or R).
2. **Determine the branch** (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the positions of the key's color cards:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half.
3. **Apply the corresponding rule** for the key and branch, using the inspection color of the other key (K1→G, K2→R, K3→B).
4. **Execute the rearrangement** as described in the rule, ensuring the queue maintains six distinct cards.
5. **Check for the goal state** after each press. Reaching the goal ends the attempt with reward 1; otherwise, continue within the budget.

---

## Conditional Rules

### **K1 (Blue, Inspection Color: G)**
- **BOTH_LEFT**:  
  - Swap the two **Blue** cards with the two **Green** cards in positions 4–6.  
  - Example: Blue cards in positions 1–3 → swap with Green cards in 4–6.  
- **BOTH_RIGHT**:  
  - Swap the two **Blue** cards with the two **Green** cards in positions 1–3.  
  - Example: Blue cards in positions 4–6 → swap with Green cards in 1–3.  
- **SPLIT**:  
  - Swap the **Blue** cards to positions 1 and 4 (left and right halves).  
  - Example: Blue cards in positions 3 and 6 → swap to 1 and 4.  

**Unresolved Cases**:  
- When **Blue** cards are in **BOTH_RIGHT**, the rule for swapping with **Green** cards in 1–3 is untested.  
- **SPLIT** rules may vary based on specific positions (e.g., step 5 in H06 shows no change).

---

### **K2 (Green, Inspection Color: R)**
- **BOTH_LEFT**:  
  - Swap the two **Green** cards with the two **Red** cards in positions 4–6.  
  - Example: Green cards in 1–3 → swap with Red cards in 4–6.  
- **BOTH_RIGHT**:  
  - Swap the two **Green** cards with the two **Red** cards in positions 1–3.  
  - Example: Green cards in 4–6 → swap with Red cards in 1–3.  
- **SPLIT**:  
  - Swap the **Green** cards to positions 1 and 5 (left and right halves).  
  - Example: Green cards in 2 and 5 → swap to 1 and 5.  

**Unresolved Cases**:  
- **SPLIT** rules for **Green** cards in H05 and H09 show conflicting behavior (e.g., no change in H05).  
- **BOTH_LEFT** rules for swapping with **Red** cards in 4–6 are untested.

---

### **K3 (Red, Inspection Color: B)**
- **BOTH_LEFT**:  
  - Swap the two **Red** cards with the two **Blue** cards in positions 4–6.  
  - Example: Red cards in 1–3 → swap with Blue cards in 4–6.  
- **BOTH_RIGHT**:  
  - Swap the two **Red** cards with the two **Blue** cards in positions 1–3.  
  - Example: Red cards in 4–6 → swap with Blue cards in 1–3.  
- **SPLIT**:  
  - Swap the **Red** cards to positions 1 and 5 (left and right halves).  
  - Example: Red cards in 2 and 5 → swap to 1 and 5.  

**Unresolved Cases**:  
- **SPLIT** rules for **Red** cards in H06 and H09 show conflicting behavior (e.g., no change in H06).  
- **BOTH_RIGHT** rules for swapping with **Blue** cards in 1–3 are untested.

---

## Resolved Rules (Supported by Multiple Sources)
- **K1 (B)**:  
  - **BOTH_LEFT**: Swap with **G** in 4–6 (H01, H07, H12, H14).  
  - **BOTH_RIGHT**: Swap with **G** in 1–3 (H01, H12, H14, H18).  
  - **SPLIT**: Swap to 1 and 4 (H01, H04, H09, H12).  
- **K2 (G)**:  
  - **BOTH_LEFT**: Swap with **R** in 4–6 (H01, H07, H12, H14).  
  - **BOTH_RIGHT**: Swap with **R** in 1–3 (H01, H12, H14, H18).  
  - **SPLIT**: Swap to 1 and 5 (H01, H04, H09, H12).  
- **K3 (R)**:  
  - **BOTH_LEFT**: Swap with **B** in 4–6 (H01, H07, H12, H14).  
  - **BOTH_RIGHT**: Swap with **B** in 1–3 (H01, H12, H14, H18).  
  - **SPLIT**: Swap to 1 and 5 (H01, H04, H09, H12).

---

## Unresolved Cases
1. **K1 (B)**:  
   - **BOTH_RIGHT**: Swapping with **G** in 1–3 is untested (H06, H09).  
   - **SPLIT**: Conflicting behavior in H06 (no change vs. swap).  
2. **K2 (G)**:  
   - **BOTH_LEFT**: Swapping with **R** in 4–6 is untested (H06, H09).  
   - **SPLIT**: Conflicting behavior in H05 (no change vs. swap).  
3. **K3 (R)**:  
   - **BOTH_RIGHT**: Swapping with **B** in 1–3 is untested (H06, H09).  
   - **SPLIT**: Conflicting behavior in H06 (no change vs. swap).  

---

## Notes
- **Failed submissions** (e.g., H05, H06) may indicate rule exceptions or untested scenarios.  
- **Terminal reward 0** indicates the goal was not reached within the budget, but individual steps may still be valid.  
- **Consistency** is prioritized for **BOTH_LEFT**/**BOTH_RIGHT** rules, while **SPLIT** cases require further validation.