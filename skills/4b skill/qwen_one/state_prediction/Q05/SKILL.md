

**Skill: Rearrangement by Color Position**  
For each key press, identify the two cards of the color assigned to the key (e.g., K1: B, K2: R, K3: G). Based on their positions in the queue:  
- **BOTH_LEFT**: Swap the two cards with the first two positions of the queue.  
- **BOTH_RIGHT**: Swap the two cards with the first two positions of the queue.  
- **SPLIT**: Swap the two cards with the first two positions of the queue.  

**Rules**:  
- When both cards are in the same half (left or right), the two cards are swapped with the first two positions of the queue.  
- If the cards are split (one in each half), they are swapped with the first two positions of the queue.  

**Evidence**:  
- **H01**: K2 (R) with both in **BOTH_RIGHT** (positions 4 and 6) → R30 (originally at 4) moved to position 2, R54 (position 6) remains.  
- **H02**: K2 (R) with both in **BOTH_LEFT** (positions 1 and 2) → R10 (position 1) moved to position 2, R45 (position 2) moved to position 3.  
- **H03**: K2 (R) with **SPLIT** (positions 1 and 4) → R88 (position 1) and R52 (position 4) swapped with first two positions.  
- **H04**: K3 (G) with both in **BOTH_RIGHT** (positions 4 and 6) → G86 (position 4) moved to position 1, G77 (position 6) remains.  

**Unresolved Cases**:  
- Trajectory H07 (K1: B) with both cards in **BOTH_LEFT** results in a complex rearrangement not fully explained by the rule.  
- Trajectory H14 (K1: B) with split cards shows inconsistent behavior.  

**Applicability**:  
- The rule applies to most trajectories, but exceptions exist in cases where the queue's state is more complex (e.g., overlapping swaps).  

**Conclusion**:  
The skill identifies the two cards of the key's color, determines their position branch, and swaps them with the first two positions of the queue. This rule works for most cases but requires refinement for edge scenarios.