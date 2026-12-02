

### Skill: Card Rearrangement Based on Color Case

**Supported Rules**  
When pressing a key (K1: R, K2: B, K3: G), determine the case of the two cards of that color:  
- **BOTH_LEFT**: Swap the two cards.  
- **BOTH_RIGHT**: Swap the two cards.  
- **SPLIT**: Move the **rightmost** card to the right half (position 6) and leave the left card in the left half.  

**Applicability**  
This rule applies when the two cards of the color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (one in each half). The same key and case always use the same rearrangement rule.  

**Unresolved Cases**  
- **Ambiguity in SPLIT Behavior**: In some trajectories (e.g., H01, H03), the split case resulted in swapping cards, while in others (e.g., H03), the right card was moved to the right half. This suggests potential variations in behavior for different keys or cases, which require further observation.  

**Citations**  
- **BOTH_LEFT Swap**: H01 (R cards in positions 1 and 3 swapped to 1 and 3).  
- **BOTH_RIGHT Swap**: H01 (G cards in positions 4 and 5 swapped to 4 and 5).  
- **SPLIT Right Card Movement**: H03 (G card at position 2 moved to position 6).  
- **SPLIT Swap**: H01 (B cards in positions 3 and 6 swapped to 3 and 6).  

**Note**: The skill assumes consistent rules for each key and case. Unresolved variations may require additional trajectories for refinement.