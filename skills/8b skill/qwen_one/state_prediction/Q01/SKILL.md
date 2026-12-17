

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (Red):**  
   - **Action:** Swap the two Red cards in the queue.  
   - **Applicability:** Always swap the two Red cards, regardless of their positions.  
   - **Example:** In `H01`, pressing K1 swaps R4 (position 1) and R8 (position 4).  

2. **K2 (Blue):**  
   - **Action:**  
     - **If split (SPLIT):** Swap the two Blue cards.  
     - **If both in same half (BOTH_LEFT or BOTH_RIGHT):** Move the **later** Blue card to the end of the queue.  
   - **Applicability:** Depends on the positions of the two Blue cards.  
   - **Example:**  
     - In `H01` (SPLIT), pressing K2 swaps B7 (position 3) and B2 (position 6).  
     - In `H02` (BOTH_RIGHT), pressing K2 moves B12 (position 6) to position 5.  

3. **K3 (Green):**  
   - **Action:** Swap the two Green cards in the queue.  
   - **Applicability:** Always swap the two Green cards, regardless of their positions.  
   - **Example:** In `H03`, pressing K3 swaps G16 (position 1) and G62 (position 2).  

**Unresolved Cases:**  
- **K2 (Blue) in BOTH_RIGHT:** When both Blue cards are in the second half (positions 4–6), the rule to move the later card to the end may not consistently apply (e.g., `H02` shows movement to position 5 instead of 6). Further observations are needed to confirm the exact behavior.  

**Citations:**  
- `H01`, `H02`, `H03`, `H06`, `H07`, `H09`, `H12`, `H15`, `H16`, `H19`, `H20` provide evidence for the rules.  

**Note:** This skill assumes that the "later" card in the same half is the one further to the right. Adjustments may be required for edge cases.