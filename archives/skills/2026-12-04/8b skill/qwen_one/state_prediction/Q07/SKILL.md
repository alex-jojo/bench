

### Skill: Color Position-Based Key Press Strategy

**Supported Rules:**
1. **BOTH_LEFT (Both cards in positions 1–3):** Press the key to swap the two cards of the color.  
2. **BOTH_RIGHT (Both cards in positions 4–6):** Press the key to swap the two cards of the color.  
3. **SPLIT (One card in 1–3, one in 4–6):** Press the key to move the left card to the right half (position 4–6) and the right card to the left half (position 1–3), maintaining their relative order.  

**Applicability:**  
- Use the key corresponding to the color of the cards.  
- Determine the card positions before pressing to classify the case (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- Apply the rule based on the case.  

**Unresolved Cases:**  
- **Ambiguity in SPLIT Movement:** The exact mechanics of moving cards between halves may vary depending on the queue state. For example, in H03, pressing K1 (B) when split moved one B to the right half but left the other in place. Further observations are needed to confirm consistency.  

**Evidence from Trajectories:**  
- **H02 (K2/R split):** R cards at positions 2 and 4 (split) → moved to 3 and 5 (right half).  
- **H05 (K3/G BOTH_LEFT):** G cards at 2 and 3 → swapped to 2 and 3 (confirmed via step-by-step swaps).  
- **H03 (K1/B split):** B cards at 3 and 6 → moved to 5 and 6 (left B to right half, right B remained).  

**Usage:**  
- Always check the positions of the two cards of the target color before pressing.  
- Apply the rule based on their relative positions to achieve the goal efficiently.  

**Note:** This skill assumes consistent behavior across all instances. Variations in movement mechanics (e.g., H06) may require further refinement.