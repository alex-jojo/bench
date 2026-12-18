---
name: color-position-based-rearrangement-schema
description: |
  Abstract skill defining the conditional card movement logic based on color and position cases for keys K1, K2, K3
---

# Color-Position Based Rearrangement Schema

## Purpose
Define the high-level procedural pattern for conditional card rearrangement based on color and position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) for keys K1 (G), K2 (R), and K3 (B).

## When to Use
When executing key presses (K1, K2, K3) that require conditional card movement based on the relative positions of cards of the associated color.

## Inputs / Expected Context
- Current queue state with six distinct card IDs
- Inspection color mapping: K1→G, K2→R, K3→B
- Color position case classification (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. **Identify Key and Color**: Determine the key (K1, K2, K3) and its associated color (G, R, B).
2. **Classify Position Case**: Check if the two cards of the color are in BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT (one in each half).
3. **Apply Conditional Rule**:
   - **For BOTH_LEFT**: 
     - K1 (G): Swap with right half cards (positions 4-6)
     - K2 (R): Shift both cards right by one position
     - K3 (B): No change
   - **For BOTH_RIGHT**: 
     - K1 (G): Swap with left half cards (positions 1-3)
     - K2 (R): Shift both cards left by one position
     - K3 (B): Swap with left half cards (positions 1-3)
   - **For SPLIT**: 
     - K1 (G): Move left card to position 1
     - K2 (R): Move left card to position 1
     - K3 (B): Move left card to position 1 and right card to position 4
4. **Execute Rearrangement**: Apply the determined movement to the queue.

## Verification
- Confirm the position case classification matches the observed card positions.
- Validate the movement aligns with the specific key-color rule (e.g., K1 SPLIT → left G to position 1).

## Constraints / Guardrails
- Rules are color-specific and case-dependent; no universal movement patterns.
- Unobserved cases (e.g., K3 BOTH_LEFT) require fallback to lower-level skill implementations.
- Preserves the distinct behavioral patterns from source skills (e.g., K2 BOTH_LEFT vs. K3 BOTH_RIGHT).

## Output
- Updated queue state after applying the conditional rearrangement based on key, color, and position case.
