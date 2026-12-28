---
name: state-prediction-q12-h17
description: |
  Skill: Key-Color Rearrangement Rules
---

```markdown
# Skill: Key-Color Rearrangement Rules

## Supported Rules
1. **K1 (B) with SPLIT**: Swap the front B card with position 2 and the back B card with position 5.  
   - **Observation**: Trajectory H17, step 1: B87 (1) → 2, B79 (4) → 5.  
   - **Applicability**: When both B cards are in split positions (1-3 and 4-6).  

2. **K2 (G) with SPLIT**: Swap the back G card with position 3.  
   - **Observation**: Trajectory H17, step 2: G5 (6) → 3.  
   - **Applicability**: When G cards are split (one in front, one in back).  

3. **K2 (G) with BOTH_LEFT**: Swap the front G card with position 2 and the back G card with position 6.  
   - **Observation**: Trajectory H17, step 3: G8 (1) → 2, G5 (3) → 6.  
   - **Applicability**: When both G cards are in the front half (positions 1-3).  

4. **K3 (R) with BOTH_RIGHT**: Swap the two R cards with positions 1 and 5.  
   - **Observation**: Trajectory H17, step 5: R68 (6) → 1, R56 (5) → 5.  
   - **Applicability**: When both R cards are in the back half (positions 4-6).  

## Unresolved Cases
- **K2 (G) with SPLIT**: The rule for swapping the back G card to position 3 is consistent in steps 2 and 4, but the front G card remains unchanged in step 2 (G8 stays at 1). This may suggest a partial rule, but no conflicting evidence exists.  
- **K2 (G) with BOTH_LEFT**: The rule for swapping the front G card to position 2 and back G to 6 is consistent in steps 3 and 6.  

## Terminal Outcome
The goal was reached (reward 1) within budget 6, confirming the rules' validity in achieving the target queue.  
```
