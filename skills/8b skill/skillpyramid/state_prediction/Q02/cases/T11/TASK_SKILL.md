# Predict K3 Rearrangement for BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Red) when both Red cards are in the left half (positions 1-3), using predefined rearrangement rules derived from observed patterns.

## Possible Strategies
1. Confirm K3's inspection color (Red) and position case (BOTH_LEFT)
2. Identify source positions containing both Red cards in the left half
3. Apply the predefined rule for Red-BOTH_LEFT case: swap Red cards with positions 4 and 6
4. Generate next_state by reordering cards according to the rule

## Retrieved Lessons
- **K3 BOTH_RIGHT Rule**: Swap left Red card with position 1 (from state-prediction-q02-h08)
- **General Color-Position Strategy**: Use position-based swaps for consistent transformations (from hierarchical-card-rearrangement-color-position)
- **Unresolved Cases**: K3's BOTH_LEFT behavior requires inferred logic based on observed patterns

## Execution Checklist
1. **Confirm Color/Case**: Verify K3 inspects Red and case is BOTH_LEFT
2. **Identify Positions**: Locate Red cards at positions 1 and 3
3. **Apply Rule**: Swap position 1 (R81) with 4 (G91), and position 3 (R72) with 6 (B97)
4. **Generate State**: Construct new queue with updated positions

## Cautions
- Assumes fixed rule for Red-BOTH_LEFT: swap with positions 4 and 6
- Requires explicit rule definitions for accurate prediction
- Unobserved cases may behave differently without further validation

Current observations and environment feedback always override this skill.