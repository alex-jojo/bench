

### Skill: Key Press Rearrangement Rules for Q11

**Rules for each key based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT):**

1. **K1 (Inspects R):**
   - **BOTH_LEFT (R cards in positions 1-3):**  
     Swap the first R to position 2 and the second R to position 4.  
     *Example:* H06 Step 1: R80 (pos 4) and R40 (pos 5) → R40 (pos 2), R80 (pos 4).  
   - **BOTH_RIGHT (R cards in positions 4-6):**  
     Swap the first R to position 2 and the second R to position 4.  
     *Example:* H06 Step 1: R80 (pos 4) and R40 (pos 5) → R40 (pos 2), R80 (pos 4).  
   - **SPLIT:**  
     Not fully resolved; observed cases (e.g., H13) suggest moving the right B card to position 3 and left to position 4, but R behavior is unclear.

2. **K2 (Inspects G):**  
   - **BOTH_RIGHT (G cards in positions 4-6):**  
     Move the first card (position 1) to the end.  
     *Examples:* H01 Step 1 (R89→pos 6), H02 Step 1 (B81→pos 6).  
   - **SPLIT (G cards in positions 1-3 and 4-6):**  
     Move the right G card to the end.  
     *Example:* H04 Step 1: G35 (pos 5) → pos 6.  

3. **K3 (Inspects B):**  
   - **SPLIT (B cards in positions 1-3 and 4-6):**  
     Swap the right B card to position 3 and the left B card to position 4.  
     *Example:* H13 Step 1: B33 (pos 4) and B31 (pos 6) → B31 (pos 3), B33 (pos 4).  

**Unresolved Cases:**  
- K1's behavior for **SPLIT** (R cards in positions 1-3 and 4-6) is not observed in successful trajectories.  
- K2's **BOTH_LEFT** (G cards in positions 1-3) is not tested in provided data.  

**Citations:**  
- H01, H02, H06, H13, H04 for K2 and K3 rules.  
- H06 for K1's BOTH_RIGHT behavior.  

This skill applies to future tasks with the same instance and inspection_colors.