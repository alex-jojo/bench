

**Skill:**  
When a key (K1, K2, or K3) is pressed, the two cards of its associated color are moved to the **front and back** of the queue. If the two cards are **split** (one in the front half and one in the back half), they are swapped to the **front and back**. If both cards are in the **front half**, they are moved to the **back half**, and vice versa. This rearrangement ensures the two cards of the key's color are positioned at the extremes of the queue.  

**Supported Rules:**  
- **Split (BOTH_LEFT/BOTH_RIGHT):** When the two cards are in different halves, pressing the key swaps them to the front and back.  
- **Both in Front (BOTH_LEFT):** Cards are moved to the back.  
- **Both in Back (BOTH_RIGHT):** Cards are moved to the front.  

**Unresolved Cases:**  
- Trajectory H03 shows K3 (B) moving B cards from positions 1 and 6 to 1 and 3, which does not align with the "front and back" rule. This may indicate a special case or a different rule for certain color distributions.  
- Trajectory H06 shows K3 (B) moving B cards from positions 2 and 6 to 2 and 6, suggesting no change, which may be due to the cards already being in the correct positions for the goal.  

**Evidence:**  
- **H01:** K1 (G) moves G cards from split positions (4,6) to (5,6) and then to (1,6).  
- **H02:** K3 (B) moves B cards from split (2,6) to (1,2).  
- **H04:** K2 (R) moves R cards from (4,6) to (4,6), indicating no change when both are in the back.  
- **H08:** K3 (B) moves B cards from (1,3) to (1,3), suggesting no change when both are in the front.  

**Conclusion:**  
The rule applies generally, but exceptions exist for specific configurations. The skill emphasizes the "front and back" movement, with adjustments based on initial positions.