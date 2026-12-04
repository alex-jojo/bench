## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

**Explicit Rules**:
- When pressing a key with split color cards, move the left-side card of that color to the front of the left half (positions 1-3) and the right-side card to the end of the right half (positions 4-6).
- When K1 (G) is pressed with SPLIT, swap positions 1 and 3. When K2 (R) is pressed with SPLIT, swap positions 1 and 3. When K3 (B) is pressed with BOTH_RIGHT, swap positions 2 and 4. When K3 (B) is pressed with SPLIT, move left B to position 1 and right B to position 4.
- When K1 (G) detects BOTH_RIGHT, swap positions 2 and 6. When both R cards are in the right half, pressing K2 swaps positions 2 and 6. When both B cards are in the left half, pressing K3 swaps positions 3 and 5.

**Guardrails**:
- If the current card configuration for the chosen key does not match any previously observed case (e.g., K3/BOTH_RIGHT), skip the action to avoid undefined behavior.
- When pressing a key, first verify the exact positions of both inspected-color cards. Apply swaps strictly according to pre-defined position mappings for each key/color state combination (e.g., K1-SPLIT: swap left-half occurrence with position 3, not position 1).