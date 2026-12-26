# Queue Rearrangement for K2 (G) in SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color G) when the two G cards are in SPLIT positions (one in left half, one in right half).

## Possible Strategies
Apply the key-specific rule for K2 when G cards are split: move the right G card to the end of the queue (position 6). This rule is derived from observed patterns in state-prediction-q11-h10 and state-prediction-q11-h12.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: Confirms that key-specific rules depend on color and position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q11-h10**: Observed that pressing K2 when G cards are split moves the right G card to position 6.
- **state-prediction-q11-h12**: Confirmed that K2 has distinct rules for different position cases, including SPLIT.

## Execution Checklist
1. **Identify target color**: K2 inspects color G (from inspection_colors map).
2. **Locate G cards**: In current queue [G11, R53, B53, B56, G31, R70], G cards are at positions 1 (left half) and 5 (right half) → SPLIT case.
3. **Apply K2 rule for SPLIT**: Move the right G card (G31 at position 5) to position 6.
4. **Compute new queue**: [G11, R53, B53, B56, R70, G31].

## Cautions
- This rule applies only when G cards are in SPLIT positions. If they were in BOTH_LEFT or BOTH_RIGHT, different rules would apply.
- The queue maintains the same card IDs; only positions change.
- Position indices are 1-based (positions 1-3 = left half, 4-6 = right half).

Current observations and environment feedback always override this skill.