

### Skill: Key Press Rearrangement Rules for Q08

**Key K1 (Inspects Green - G):**  
- **BOTH_LEFT (positions 1-3):** Swaps the two Gs to positions 2 and 6.  
  *Example:* H10 Step 1: Gs at positions 2 and 3 → after K1, Gs at 2 and 6.  
- **SPLIT (one G in 1-3, one in 4-6):** Moves the G in positions 1-3 to position 1, and the G in 4-6 to position 5.  
  *Example:* H01 Step 1: Gs at 4 and 6 → after K1, Gs at 5 and 6 (G55 moved to 5, G12 stays).  
- **BOTH_RIGHT (positions 4-6):** Swaps the two Gs to positions 5 and 6.  
  *Example:* H01 Step 2: Gs at 5 and 6 → after K1, Gs remain at 5 and 6 (no change).  

**Key K2 (Inspects Red - R):**  
- **BOTH_LEFT (positions 1-3):** Swaps the two Rs to positions 2 and 4.  
  *Example:* H01 Step 3: Rs at 1 and 3 → after K2, Rs at 2 and 4.  
- **SPLIT (one R in 1-3, one in 4-6):** Moves the R in 1-3 to position 3, and the R in 4-6 to position 5.  
  *Example:* H04 Step 1: Rs at 4 and 6 → after K2, Rs at 3 and 5.  
- **BOTH_RIGHT (positions 4-6):** Swaps the two Rs to positions 5 and 6.  
  *Example:* H04 Step 3: Rs at 5 and 6 → after K2, Rs remain at 5 and 6.  

**Key K3 (Inspects Blue - B):**  
- **BOTH_LEFT (positions 1-3):** Swaps the two Bs to positions 1 and 4.  
  *Example:* H01 Step 4: Bs at 2 and 4 → after K3, Bs at 1 and 4.  
- **SPLIT (one B in 1-3, one in 4-6):** Moves the B in 1-3 to position 1, and the B in 4-6 to position 6.  
  *Example:* H01 Step 4: Bs at 2 and 6 → after K3, Bs at 1 and 6.  
- **BOTH_RIGHT (positions 4-6):** Swaps the two Bs to positions 4 and 6.  
  *Example:* H01 Step 5: Bs at 4 and 6 → after K3, Bs remain at 4 and 6.  

**Unresolved Cases:**  
- H02 Step 1 (K3, SPLIT): The rule for K3 when SPLIT may involve more complex swaps not fully captured by the above, as the B cards' movement doesn't align with the proposed pattern.  
- H16 Step 5 (K3, BOTH_LEFT): The Bs were at positions 1 and 2, but the after state shows Bs at 1 and 6, suggesting a possible exception or additional rule.  

**Application:** For each key press, identify the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on the two cards of the inspected color, then apply the corresponding rearrangement rule. Use the examples from H01, H04, H10, and H18 to validate.