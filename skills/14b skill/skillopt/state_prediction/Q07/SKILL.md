

## Position Evaluation Protocol
Before pressing any key, explicitly verify the positions of both cards of the target color:
1. If both are in positions 1-3 → use BOTH_LEFT
2. If both are in positions 4-6 → use BOTH_RIGHT
3. If split between halves → use SPLIT
This determines the rearrangement rule applied.

## Color-Based Key Selection
Always use the key corresponding to the color that needs rearrangement. K1=B, K2=R, K3=G based on inspection_colors.

## Position Verification
After each key press, recheck card positions for the next action. The queue state changes dynamically, so previous position analysis is invalid for subsequent steps.

## Goal Alignment
If the current queue state matches the target configuration, immediately stop to avoid wasting actions. This is critical for maximizing reward in budget-constrained tasks.
