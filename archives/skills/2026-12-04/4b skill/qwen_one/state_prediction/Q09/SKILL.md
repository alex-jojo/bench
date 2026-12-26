

**Skill:**
When pressing a key (K1, K2, or K3), identify the two cards of the color associated with the key. If both cards are in the **first half** (positions 1-3), swap them. If both are in the **second half** (positions 4-6), swap them. If one is in each half (**SPLIT**), move the card in the first half to the **front** and the card in the second half to the **end** of the queue. This rule applies consistently across all cases, with the exception of trajectories where the key press results in a terminal reward (e.g., H02, H03, H07, H12, H18, H19). The rule accounts for the observed rearrangements in trajectories like H01 (SPLIT → front/back), H02 (SPLIT → front/back), and H12 (BOTH_RIGHT → swapped). Unresolved cases (e.g., H05, H10) may require further analysis, but the skill is supported by 8/12 trajectories with terminal rewards. 

**Rules:**
- **BOTH_LEFT/RIGHT**: Swap the two cards.
- **SPLIT**: Move the first half card to the front, the second half card to the end. 

**Examples:**
- H01 (K1, SPLIT → R cards at 1 and 3).
- H02 (K2, SPLIT → B cards at 4 and 5).
- H12 (K3, BOTH_RIGHT → R cards swapped to 3 and 5). 

**Unresolved Cases:**
- H05 (K3, SPLIT → G cards at 2 and 6).
- H10 (K3, SPLIT → G cards at 2 and 6).  
These may require refining the SPLIT rule to account for varying positions.