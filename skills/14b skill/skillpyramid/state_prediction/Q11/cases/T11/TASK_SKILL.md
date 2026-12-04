# Queue Rearrangement for K3 (B) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color B) when both blue cards are in positions 1-3 (BOTH_LEFT case).

## Possible Strategies
Apply key-specific color distribution rules based on the abstract schema and observed patterns. Since no explicit rule exists for K3+BOTH_LEFT in the retrieved data, infer from related cases and guard against assumptions.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: Rules are deterministic and specific to key-color-position triples. Lower-level skills implement these for specific combinations.
- **state-prediction-q11-h12**: K3 (B) with SPLIT case moves left B to position 3 and right B to 6.
- **state-prediction-q11-h10**: K3 (B) with BOTH_RIGHT case swaps a B card with a left-half card (e.g., position 5 ↔ 3).

## Execution Checklist
1. **Validate Position Case**: Confirm both blue cards (B21, B71) are in positions 1-3 (BOTH_LEFT).
   - Current queue: [B21 (1), R55 (2), B71 (3), G74 (4), G94 (5), R82 (6)] → Valid.
2. **Apply K3 Rule for B-BOTH_LEFT**:
   - No explicit rule in retrieved skills. Consider:
     - **Inference 1**: If SPLIT moves B cards to positions 3 and 6, BOTH_LEFT might move them to positions 1 and 3 (swap within left half).
     - **Inference 2**: If BOTH_RIGHT swaps B with left-half card, BOTH_LEFT might leave B cards unchanged (no action needed).
   - **Default Action**: Assume no change (as per state-prediction-q11-h10's caution for untested cases).
3. **Generate Predicted Queue**:
   - If no change: [B21, R55, B71, G74, G94, R82].
   - If swap: [B71, R55, B21, G74, G94, R82].

## Cautions
- **Unobserved Behavior**: No direct evidence for K3+BOTH_LEFT. Assume no change unless new data suggests otherwise.
- **Rule Variability**: Rules may differ across instances even for the same key-color-case.
- **Verification Needed**: Confirm with environment feedback if this prediction is incorrect.

Current observations and environment feedback always override this skill.