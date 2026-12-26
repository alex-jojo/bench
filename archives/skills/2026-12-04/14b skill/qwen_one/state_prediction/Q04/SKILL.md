

### Skill for Instance Q04

**Key Actions and Rules:**

For each key (K1, K2, K3), the action depends on the positions of the two cards of the color it inspects (R, G, B respectively):

1. **BOTH_LEFT (both cards in positions 1–3):**  
   - Pressing the key swaps the two cards to the **front**, with the **rightmost** card of the pair moving to position 1, and the **leftmost** card of the pair moving to position 3. The original first card (position 1) shifts to position 2.  
   - **Example:** In H01, K3 (blue) is pressed when both blue cards are in positions 2–3. After the press, the blue cards are in positions 1 and 3.

2. **BOTH_RIGHT (both cards in positions 4–6):**  
   - Pressing the key swaps the two cards to the **end**, with the **leftmost** card of the pair moving to position 5, and the **rightmost** card of the pair moving to position 6. The original sixth card shifts to position 4.  
   - **Example:** In H11, K2 (green) is pressed when both green cards are in positions 5–6. After the press, they are in positions 5–6 (unchanged in this case, but the rule applies generally).

3. **SPLIT (one card in positions 1–3, the other in 4–6):**  
   - Pressing the key swaps the two cards, moving the **rightmost** card to position 1 (front) and the **leftmost** card to position 5 (just before the end).  
   - **Example:** In H02, K2 (green) is pressed when the green cards are in positions 4 and 6. After the press, the rightmost green (position 6) moves to front, and the leftmost green (position 4) moves to position 5.

**Applicability and Notes:**  
- These rules apply consistently across successful trajectories (e.g., H01, H02, H04, H11, H12, H13, H14, H19).  
- Failed trajectories (e.g., H03, H05, H06, H07, H08, H09, H10, H15, H16, H17, H20) often involve incorrect key presses or insufficient steps to reach the goal, but individual steps still follow the above rules.  
- **Unresolved cases:** Trajectories where the same key is pressed multiple times with overlapping or ambiguous card positions (e.g., H03, H05) may require additional context or refinement.  

**Summary:**  
Use the key corresponding to the color of the two cards in the queue. If they are in the **left half**, move the rightmost to front and the leftmost to position 3. If in the **right half**, move the leftmost to position 5 and the rightmost to end. If **split**, move the rightmost to front and the leftmost to position 5.  

**Citations:** H01, H02, H04, H11, H12, H13, H14, H19.