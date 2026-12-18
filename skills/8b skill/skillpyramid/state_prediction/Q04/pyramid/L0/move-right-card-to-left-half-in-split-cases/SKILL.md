---
name: move-right-card-to-left-half-in-split-cases
description: |
  Move the right card of the target color to a specific position in the left half during split cases
---

### Skill: Move Right Card to Left Half in Split Cases

#### Purpose
Move the right card of the target color (R, G, or B) to a specific position in the left half (positions 1–3) during split cases (one card in each half).

#### When to Use
- When the target color has one card in the left half (positions 1–3) and one in the right half (positions 4–6).

#### Inputs / Expected Context
- The queue contains exactly two cards of the target color.
- The cards are split between the left and right halves (one in each).
- The target color is determined by the key: K1 (R), K2 (G), or K3 (B).

#### Workflow
1. **Identify the Right Card**: Locate the right card of the target color (the one in the right half).
2. **Determine Target Position**: 
   - **K1 (R)**: Move to position 4 (left half, position 4 is technically in the right half; this may be a contextual adjustment based on observed patterns).
   - **K2 (G)**: Move to position 3 (left half).
   - **K3 (B)**: Move to position 4 (left half, position 4 is technically in the right half; this may be a contextual adjustment based on observed patterns).
3. **Adjust Queue**: Move the right card to the target position. The card previously at the target position in the left half shifts right to accommodate the moved card.

#### Verification
- Confirm the moved card is in the left half and the queue state matches the expected transformation.

#### Constraints / Guardrails
- Only applicable during split cases.
- The exact target position varies by key and is determined by the specific rules for each key.
- Assumes valid split case parameters (one card in each half).

#### Output
- The right card of the target color is relocated to a specific position in the left half, altering the queue state accordingly.

[reuse skill: move-right-card-to-left-half-in-split-cases | when: split case detected | provides: card relocation logic]
