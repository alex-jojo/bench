

**Skill: Color Swap Based on Positional Case**  
When pressing a key (K1/G, K2/B, K3/R), identify the two cards of the assigned color. Depending on their positions:  
- **BOTH_LEFT**: Swap the two cards within the left half (positions 1-3).  
- **BOTH_RIGHT**: Swap the two cards within the right half (positions 4-6).  
- **SPLIT**: Move the left card to the right half and the right card to the left half.  

**Applicability**:  
- **K1 (G)**: Observed in trajectories like H01 (split), H03 (both right), H07 (split).  
- **K2 (B)**: Observed in H01 (split), H04 (split), H07 (both right).  
- **K3 (R)**: Observed in H08 (split), H10 (split), H14 (split).  

**Unresolved Cases**:  
- Trajectory H03 (K1/G, both right): Cards remain in right half, but first three positions change, suggesting additional rules.  
- Trajectory H07 (K2/B, both right): Cards stay in right half, but other cards shift, indicating possible interactions with other colors.  

**Evidence**:  
- **H01**: K2 (B, split) → B cards swapped to left half.  
- **H04**: K2 (B, split) → Left B card moved to right half.  
- **H07**: K2 (B, both right) → Cards remain in right half.  
- **H14**: K3 (R, split) → R cards swapped to left and right.  

**Conclusion**: The skill applies consistently for **BOTH_LEFT** and **BOTH_RIGHT** swaps, but **SPLIT** cases show variable behavior, requiring further refinement.