# Complete skill directory

## File SKILL.md

---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Associations
- K1 inspects red (R), K2 inspects green (G), K3 inspects blue (B)
- Only the color-specific key can directly manipulate target cards. For blue cards, **always use K3**.

### Branch Classification Rules
1. **BOTH_LEFT**: Both inspected color cards are in positions 1-3
2. **BOTH_RIGHT**: Both inspected color cards are in positions 4-6
3. **SPLIT**: Cards are in different halves
- Use the branch classification to determine valid rearrangement rules (see [references/transition-rules.md](references/transition-rules.md) for examples)

### Avoid Oscillation
- Do not press the same key with the same branch multiple times consecutively
- If progress stalls, switch to the color-specific key for target cards

### Key-Specific Rearrangement Rules

Apply these rules based on the key, inspected color, and branch (BOTH_LEFT/SPLIT/BOTH_RIGHT):

- **K1 (R inspection):**
  - **BOTH_LEFT**: Swap positions 4 and 5
  - **BOTH_RIGHT**: Swap positions 1 and 2
  - **SPLIT**: Swap positions 3 and 6 (or for R cards, swap left R to position 4 and right R to position 6)

- **K2 (G inspection):**
  - **BOTH_LEFT**: Swap positions 5 and 6
  - **BOTH_RIGHT**: Swap positions 3 and 4
  - **SPLIT**: Swap positions 3 and 6 (or for G cards, move right G to position 4)

- **K3 (B inspection):**
  - **BOTH_LEFT**: Move leftmost B to position 1, keep other B in position 3
  - **BOTH_RIGHT**: Move position 4 to 5 and 6 to 4
  - **SPLIT**: Move right B card to position 6

### Goal-Oriented Prioritization

Always prioritize these steps:
1. Ensure R21 is in position 1
2. Ensure G69 is in position 2
3. Ensure B cards occupy positions 3-4
4. Apply key rules only after verifying these positional requirements

When multiple actions are possible, select the one that most directly advances the target state.

### Critical Validation Check
Before pressing a key:
1. Verify the key's inspection color matches the target card color
2. Confirm branch classification based on current positions
3. Cross-reference with transition rules in [references/transition-rules.md](references/transition-rules.md)

### Action Validation Checklist
1. Before pressing a key, verify both target cards match the key's inspected color.
2. Confirm the action will alter the queue state (e.g., cards are not already in the required configuration).
3. For SPLIT cases, ensure the movement affects the correct half of the queue.

### Split Scenario Examples
- **K1 SPLIT**: When red cards are split, move the right red card to position 3 and the left green card to position 6. Example: Red cards at positions 1 and 4 → swap right red to 3 and left green to 6.
- **K2 SPLIT**: When green cards are split, move the right green card to position 5 and the left blue card to position 3. Example: Green cards at positions 2 and 6 → swap right green to 5 and left blue to 3.
- **K3 SPLIT**: When blue cards are split, move the right blue card to position 4 and the left green card to position 6. Example: Blue cards at positions 3 and 6 → swap right blue to 4 and left green to 6.

- See [transition rule evidence](references/transition-rule-evidence.md)

- See [transition rule examples](references/transition-rule-examples.md)


## File references/transition-rule-evidence.md

# Transition Rule Evidence

## Case Examples
- **K1-BOTH_RIGHT**: Positions 1 and 6 swapped (H05)
- **K2-BOTH_LEFT**: Positions 2 and 4 swapped (H05)
- **K3-BOTH_RIGHT**: Positions 4→5 and 6→4 (H05 corrected)
- **K1-SPLIT**: R cards swapped (H08)
- **K2-SPLIT**: Right G to position 4 (H08)
- **K3-BOTH_LEFT**: Left B to position 1 (H08)

## File references/transition-rule-examples.md

---
name: transition-rule-examples
description: Visual examples of valid transitions
---

## Example 1: K1 SPLIT
Original: [R, X, R, Y, Z, W]
Action: K1 SPLIT
Result: [R, X, Y, R, Z, W]

## Example 2: K3 BOTH_LEFT
Original: [B, B, X, Y, Z, W]
Action: K3 BOTH_LEFT
Result: [X, B, B, Y, Z, W]

## Example 3: K2 BOTH_RIGHT
Original: [G, G, X, Y, Z, W]
Action: K2 BOTH_RIGHT
Result: [G, X, G, Y, Z, W]

## File references/transition-rules.md

---
name: transition-rules
description: Exact position swaps for each key-branch combination
---

# Transition Rules Reference

## Validated Patterns

| Key | Branch   | Action Effect                          | Observed Example                              |
|-----|----------|----------------------------------------|-----------------------------------------------|
| K1  | BOTH_LEFT | Swap positions 4 and 5                 | H05 Step 1                  |
| K1  | BOTH_RIGHT | Swap positions 1 and 2               | H05 Step 2                  |
| K1  | SPLIT    | Swap positions 3 and 6                 | H08 Step 1                  |
| K2  | BOTH_LEFT | Swap positions 5 and 6                 | H05 Step 3                  |
| K2  | BOTH_RIGHT | Swap positions 3 and 4               | H08 Step 2                  |
| K2  | SPLIT    | Swap positions 3 and 6                 | H08 Step 3                  |
| K3  | BOTH_LEFT | Move leftmost B to position 1          | H08 Step 4                  |
| K3  | BOTH_RIGHT | Move position 4 → 5 and 6 → 4        | H05 Step 4                  |
| K3  | SPLIT    | Move right B card to position 6        | H08 Step 5                  |

## Application Guidance
1. Identify the color pair positions (1-3 or 4-6)
2. Match to the key's inspection color
3. Apply the exact swap pattern from this table
4. Verify the new state matches the rule's effect

