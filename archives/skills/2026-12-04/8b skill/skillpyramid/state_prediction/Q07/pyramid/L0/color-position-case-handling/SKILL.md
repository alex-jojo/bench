---
name: color-position-case-handling
description: |
  Classifies card positions into BOTH_LEFT, BOTH_RIGHT, or SPLIT for a given color.
---

## Color-Position Case Classification

### Purpose
Identify whether both cards of a target color are in the left half (positions 1–3), right half (positions 4–6), or split (one in each half).

### When to Use
- Before pressing a key (K1, K2, or K3) to determine the required rearrangement.
- When the color's card positions need to be classified into BOTH_LEFT, BOTH_RIGHT, or SPLIT.

### Inputs / Expected Context
- Current queue state (six distinct card IDs).
- Target color (B, R, or G) corresponding to the key (K1, K2, K3).
- Inspection_colors mapping: {"K1": "B", "K2": "R", "K3": "G"}.

### Workflow
1. **Identify Cards**: Locate both cards of the target color in the queue.
2. **Determine Case**:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in positions 1–3, one in 4–6.
3. **Apply Transformation**:
   - [reuse skill: color-position-case-handling | when: case determined | provides: position case classification]
   - Use color-specific rules (defined in higher-level skills) to modify the queue state based on the determined case.

### Verification
- Confirm the case classification matches the observed card positions.
- Validate the transformation aligns with the expected rules for the color and case.

### Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.

### Output
- Case classification (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the target color.
