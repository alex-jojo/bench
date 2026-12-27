---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch Determination
1. Identify the two cards of the inspected color (K1: B, K2: G, K3: R).
2. Check their positions: 
   - BOTH_LEFT if both in positions 1-3
   - BOTH_RIGHT if both in 4-6
   - SPLIT if one in each half
3. Apply rearrangement rule only to these two cards; other cards remain unchanged.

### Rearrangement Rules
- **BOTH_LEFT**: Swap cards in positions 1-3 (e.g., positions 1 and 3)
- **BOTH_RIGHT**: Swap cards in positions 4-6 (e.g., positions 4 and 6)
- **SPLIT**: Swap the cards across the halves (left to right, right to left)

### Key Rule Enforcement
When pressing a key:
- The rearrangement rule affects only the two cards of the color
- Other cards are not moved unless explicitly stated in the rule
- The same rule applies consistently for the same key and case

### Key-specific rules
- **K1 (B)**: 
  - BOTH_LEFT: Swap adjacent cards in positions 1-3 (e.g., [B24, R43] → [R43, B24])
  - SPLIT: Cross-half swap (e.g., [B24, G78, B89] → [B89, G78, B24])
  - BOTH_RIGHT: Swap adjacent cards in positions 4-6 (e.g., [B24, B89] → [B89, B24])
- **K2 (G)**: BOTH_LEFT: Swap adjacent cards in positions 1-3 (e.g., [G78, G50] → [G50, G78]); SPLIT: Cross-half swap (e.g., [G78, B24, G89] → [G89, B24, G78]); BOTH_RIGHT: Swap adjacent cards in positions 4-6 (e.g., [G78, G89] → [G89, G78])
- **K3 (R)**: Rules not yet observed in success records; require further analysis

When a key is pressed:
1. Identify the two cards of the inspected color (e.g., K1-B finds both B cards)
2. Determine their positions:
   - BOTH_LEFT if both in positions 1-3
   - BOTH_RIGHT if both in 4-6
   - SPLIT if one in each half
3. Swap these two cards in the queue
4. If the resulting state matches a recorded target, end the attempt with reward 1

When using a key with color X and SPLIT branch:
- Find both X cards in the queue
- If both in first half (1-3), swap positions 1-2
- If both in second half (4-6), swap positions 5-6
- If split, swap the X card in first half with the X card in second half

Note: Unresolved effects exist for split states; verify transitions against recorded before/after states

### Action Validation
- During BOTH_LEFT/BOTH_RIGHT: Both target color cards must remain in designated half (1-3 or 4-6)
- Always verify output state matches branch constraints

### SPLIT Rule
When cards are split between halves, swap their positions (e.g., pos 3 → pos 4, pos 2 → pos 5, etc.). Same key/branch must use identical rearrangement across steps.

### Reference: Transition Rule Evidence
[Read this reference for detailed examples of valid/invalid transitions in the error records]
