---
name: state-prediction-q09-h04
description: |
  Skill: Color-specific card movement rules for K2 and K3 using position-based case detection
---

## Skill: Color-specific Card Movement for K2 and K3

### Supported Rules
**Key K2 (Blue):**
- **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K2 moves the rightmost blue card to position 6.  
  *Example:* Step 2: Before `["B90","B42","R53","R69","G86","G64"]` → After `["B90","R53","R69","G86","G64","B42"]` (B42 moves from position 2 to 6).  
- **SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, pressing K2 moves the left blue card to position 5.  
  *Example:* Step 4: Before `["B90","G86","R69","R53","G64","B42"]` → After `["G64","G86","R69","R53","B90","B42"]` (B90 moves from position 1 to 5).  
- **BOTH_RIGHT**: When both blue cards are in positions 4–6, pressing K2 has no effect.  

**Key K3 (Green):**
- **SPLIT**: When one green card is in positions 1–3 and the other in 4–6, pressing K3 swaps their positions.  
  *Example:* Step 1: Before `["B90","B42","G64","R53","R69","G86"]` → After `["B90","B42","R53","R69","G64","G86"]` (G64 and G86 swap positions 3 ↔ 5).  
- **BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K3 moves the leftmost green card to position 2.  
  *Example:* Step 3: Before `["B90","R53","R69","G86","G64","B42"]` → After `["B90","G86","R69","R53","G64","B42"]` (G86 moves from position 4 to 2).  
- **BOTH_LEFT**: Unresolved. No trajectory step demonstrates this scenario.  

### Unresolved Cases
- **Key K3 (Green) BOTH_LEFT**: No trajectory step demonstrates this scenario.  
- **Key K1 (Red)**: No steps involving K1 were recorded.  

### Notes
- The terminal reward is 0, indicating the goal state was not achieved within the budget.  
- Rules are derived from observed transitions; untested scenarios (e.g., K3 BOTH_LEFT) remain ambiguous.  

[reuse skill: position-based-rearrangement | when: determine_position_case | provides: case-based_movement_guidance]
