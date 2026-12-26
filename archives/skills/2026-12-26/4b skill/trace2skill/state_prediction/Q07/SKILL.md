# Complete skill directory

## File SKILL.md

---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch determination
1. Find both cards of the inspected color
2. Check their positions:
   - BOTH_LEFT: both in 1-3
   - BOTH_RIGHT: both in 4-6
   - SPLIT: one in each half
3. Swap only these two cards according to the branch rule

### Key-color focus
- Always identify the two cards of the key's color (e.g., R for K2) before pressing. Only these cards should be moved.

### Enforcement
- Do not swap other cards
- Invalid swaps (e.g., moving non-color cards) result in 0 reward

### Specific key rules
For K1 (B):
- BOTH_LEFT: keep both cards in positions 1-3
- BOTH_RIGHT: keep both cards in positions 4-6
- SPLIT: swap cards between left and right halves

For K2 (R):
- If R cards are split, move the right R to the left half
- Always verify R card positions before action

For K3 (G):
- BOTH_LEFT: keep both cards in positions 1-3
- BOTH_RIGHT: keep both cards in positions 4-6
- SPLIT: swap cards between left and right halves

### Key order
Press keys in sequence: K3 (G) → K1 (B) → K2 (R) → K1 (B) → K2 (R). This pattern systematically addresses color card positions.

### Validation
After pressing, verify:
- Key's color cards are in expected positions
- Each color remains exactly twice in the queue
- Queue maintains six distinct card IDs

See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples of position-based swaps.


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### BOTH_LEFT
- Cards in positions 1-3: Swap them (e.g., R1 and R73 in positions 2-3 become R73 and R1).

### BOTH_RIGHT
- Cards in positions 4-6: Swap them (e.g., B80 and B91 in positions 1-6 become B91 and B80).

### SPLIT
- One card in 1-3, one in 4-6: Swap them (e.g., B80 (pos 1) and B91 (pos 6) become B91 (pos 1) and B80 (pos 6)).

### Validation
- After swap, the two inspected color cards must be in the new positions specified by the rule.
- All other cards remain in their original positions.

