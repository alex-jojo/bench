---
name: state-prediction-q11-h08
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
1. **K1 (R) - BOTH_LEFT**: Swaps the two G cards in the second half (positions 4-6) to reverse their order.  
   - *Observed in*: Step 1 (initial → [B63, R37, R95, B47, G73, G99]) and Step 3 (after K1 press → [R37, R95, B47, G99, B63, G73]).  
   - *Mechanism*: When both R cards are in the first half, the two G cards in positions 4-6 are swapped (e.g., G99 ↔ G73 in Step 1).  

2. **K2 (G) - BOTH_RIGHT**: Swaps the two G cards with the first half's cards, moving G cards to the first half and first-half cards to the second half.  
   - *Observed in*: Step 2 (before → [B63, R37, R95, B47, G73, G99] → after → [R37, R95, B47, G73, G99, B63]).  
   - *Mechanism*: G cards (positions 5-6) are swapped with B63 (position 1) and B47 (position 4), relocating G to the first half.  

3. **K3 (B) - SPLIT**: Moves the B card in the second half to the first half, swapping it with the last card of the first half.  
   - *Observed in*: Step 5 (before → [R37, R95, B47, B63, G73, G99] → after → [R37, B47, B63, G73, G99, R95]).  
   - *Mechanism*: B63 (position 6) swaps with R95 (position 2), placing B cards in the first half.  

### Unresolved Cases
- **K1 (R) - SPLIT**: No observed steps for this case.  
- **K2 (G) - SPLIT**: No observed steps for this case.  
- **K3 (B) - BOTH_LEFT/BOTH_RIGHT**: No observed steps for these cases.  

### Evidence
- **Trajectory H08** confirms the rules for K1 (BOTH_LEFT), K2 (BOTH_RIGHT), and K3 (SPLIT).  
- The terminal reward (1) validates the rules' cumulative effect in achieving the goal state.  
- Untested cases (e.g., K1 with SPLIT) remain unresolved but do not contradict the observed rules.  
```
