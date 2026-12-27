

**Skill: Key Press Rearrangement Rules**  
When pressing a key (K1: B, K2: R, K3: G), identify the two cards of the assigned color. Based on their positions:  
- **BOTH_LEFT**: Both cards are in positions 1–3 → Swap them with the first two cards in the queue.  
- **BOTH_RIGHT**: Both cards are in positions 4–6 → Swap them with the last two cards in the queue.  
- **SPLIT**: One card in 1–3, one in 4–6 → Swap the two cards of the color (regardless of their positions).  

**Applicability**:  
- **BOTH_LEFT**: Moves the two color cards to the front, shifting other cards right.  
- **BOTH_RIGHT**: Moves the two color cards to the back, shifting other cards left.  
- **SPLIT**: Swaps the two color cards, regardless of their original positions.  

**Unresolved Cases**:  
- Trajectory H01 (K1 on B cards in BOTH_LEFT) shows unexpected movement of non-color cards to the front, suggesting possible exceptions or additional rules.  
- Trajectory H06 (K3 on G cards in SPLIT) swaps the two G cards but does not align with the "swap" rule in all cases.  

**Evidence**:  
- **H05 (K3 on G cards in BOTH_LEFT)**: G cards moved to front.  
- **H02 (K2 on R cards in SPLIT)**: R cards swapped to middle positions.  
- **H07 (K1 on B cards in BOTH_LEFT)**: B cards remained in first half but shifted.  

This skill combines observed patterns from trajectories, prioritizing consistency across majority cases while noting exceptions.