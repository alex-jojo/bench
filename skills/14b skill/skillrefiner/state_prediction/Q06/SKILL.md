## Transition rules

Infer how the requested action changes the pre-action state by applying key-specific rules based on the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards. For each key press:
1. Identify the two cards of the inspected color.
2. Determine their configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT).
3. Apply the configuration-specific rearrangement rule for that key:
   - **K1 (G):**
     - BOTH_LEFT: Swap positions 1-3
     - SPLIT: Rotate first three cards left (positions 1-2-3 → 2-3-1)
     - BOTH_RIGHT: Swap positions 4-6
   - **K2 (B):**
     - BOTH_LEFT: Swap positions 1-2
     - SPLIT: Swap positions 2-5
     - BOTH_RIGHT: Swap positions 4-6
   - **K3 (R):**
     - BOTH_LEFT: Swap positions 1-5
     - SPLIT: Swap positions 1-4
     - BOTH_RIGHT: Swap positions 4-5
4. When SPLIT, always cross-half swap (left-half card ↔ right-half card) unless explicitly overridden by key-specific rules.

Compare recorded before/after states to validate rule application. Unresolved effects may arise from overlapping configurations or unobserved edge cases.