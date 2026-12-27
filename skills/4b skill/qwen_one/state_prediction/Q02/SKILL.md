

**Skill: Rearrangement Rules Based on Key and Branch**  
For each key and branch:  
- **BOTH_LEFT**: Swap the two cards of the color assigned to the key.  
- **BOTH_RIGHT**: Swap the two cards of the color assigned to the key.  
- **SPLIT**: Swap the two cards of the color assigned to the key.  

**Applicability**:  
- **K1 (B)**: When both blue cards are in the same half (BOTH_LEFT/BOTH_RIGHT/SPLIT), swap them.  
- **K2 (G)**: When both green cards are in the same half, swap them.  
- **K3 (R)**: When both red cards are in the same half, swap them.  

**Unresolved Cases**:  
- In **H01**, pressing K1 (blue) with both cards in the left half (BOTH_LEFT) did not swap the blue cards, but the green cards were swapped. This suggests a potential inconsistency or alternative rule for K1, but no clear pattern emerges across all trajectories. Further evidence is needed to confirm.  

**Evidence**:  
- **H03**: K3 (R) with BOTH_LEFT → swapped red cards.  
- **H07**: K1 (B) with SPLIT → swapped blue cards.  
- **H01**: K1 (B) with BOTH_LEFT → green cards swapped, not blue.  
- **H02**: K2 (G) with BOTH_LEFT → green cards moved to right, not swapped.  

**Conclusion**: The primary rule is to swap the two cards of the assigned color within the same branch. Discrepancies (e.g., H01) may indicate exceptions or additional rules not captured in the current evidence.