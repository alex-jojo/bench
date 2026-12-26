# Card Queue Rearrangement for K3 (R) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color R) when both R cards are in positions 1–3 (BOTH_LEFT). This applies to the conditional-card-rearrangement task class.

## Possible Strategies
1. **Identify the inspected color** (R for K3) and confirm both cards are in the left half (positions 1–3).
2. **Apply the K3-specific rule for BOTH_LEFT**: Rotate the first three elements **left by two positions** (e.g., `[A, B, C]` → `[C, A, B]`).
3. **Verify the transformation** aligns with observed patterns in `state-prediction-q02-h03` and other relevant skills.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides the structural pattern for conditional card swaps based on color distribution and position halves.
- **conditional-color-based-card-rearrangement-strategy**: Guides selection of lower-level skills based on the inspected color and configuration.
- **state-prediction-q02-h03**: Confirms that when K3 is pressed and R cards are in BOTH_LEFT (positions 1–3), the first three elements are rotated left by two positions.

## Execution Checklist
1. **Confirm the current queue**: `[B39, R13, R6, B77, G30, G46]`.
2. **Verify the R cards are in positions 1–3** (BOTH_LEFT): R13 (position 2), R6 (position 3).
3. **Apply the rotation rule** for K3 (BOTH_LEFT):
   - Original left half: `[B39, R13, R6]`.
   - Rotated left by two positions: `[R6, B39, R13]`.
4. **Construct the new queue**: `[R6, B39, R13, B77, G30, G46]`.

## Cautions
- The exact rule for K3's BOTH_LEFT case is inferred from `state-prediction-q02-h03` and may not be explicitly stated in the context.
- Conflicting rules (e.g., swap vs. rotation) exist in other skills (`state-prediction-q02-h06`), but the rotation rule is prioritized here due to explicit evidence in `state-prediction-q02-h03`.
- Always validate against the current observation and environment feedback to avoid assumptions.

Current observations and environment feedback always override this skill.