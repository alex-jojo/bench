---
name: position-case-detection-and-rearrangement
description: |
  Detects card position cases (BOTH_LEFT/SPLIT/BOTH_RIGHT) for K1 (G), K2 (B), K3 (R) and applies key-specific rearrangement rules based on the case.
---

# Position Case Detection and Rearrangement

## Purpose
Identifies the relative positions of a key's color cards and applies the corresponding rearrangement rule for that key and case.

## When to Use
- When determining the effect of pressing K1 (G), K2 (B), or K3 (R)
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target color for the key (G, B, or R)
- Predefined rules for each key-color combination

## Workflow
1. **Identify Card Positions**: Locate both cards of the target color in the queue.
2. **Determine Case**:
   - **BOTH_LEFT**: Both cards in positions 1-3
   - **BOTH_RIGHT**: Both cards in positions 4-6
   - **SPLIT**: One card in 1-3, one in 4-6
3. **Apply Key-Specific Rule**:
   - **K1 (G)**:
     - **BOTH_LEFT**: Move left G to position 6, right G to position 2
     - **BOTH_RIGHT**: Move left G to position 5, right G remains at 6
     - **SPLIT**: Move left G to position 2, right G remains at 6
   - **K2 (B)**:
     - **BOTH_LEFT**: Move left B to position 6, right B to position 2
     - **BOTH_RIGHT**: Move left B to position 5, right B remains at 6
     - **SPLIT**: Move left B to position 2, right B to position 5
   - **K3 (R)**:
     - **BOTH_LEFT**: Move left R to position 6, right R to position 2
     - **BOTH_RIGHT**: Move left R to position 5, right R remains at 6
     - **SPLIT**: Move left R to position 2, right R to position 5
4. **Update Queue**: Reorder the queue according to the applied rule

## Verification
- Confirm the new queue matches expected transformations from recorded examples
- Ensure the same key and case consistently apply the same rule within an instance

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

## Output
- Updated queue after applying the key's rearrangement rule for the detected case
