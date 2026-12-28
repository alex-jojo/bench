# Key-Color Rearrangement Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict queue state after K3 press with green inspection and BOTH_RIGHT case, applying color-position-based rearrangement rules.

## Possible Strategies
1. Identify green cards in current queue
2. Determine case (BOTH_RIGHT) based on positions
3. Apply K3 rule for BOTH_RIGHT: swap green cards

## Retrieved Lessons
- K3 with BOTH_RIGHT: swap green cards (from key-color-rearrangement-rules)
- Case determination based on card positions (from key-color-rearrangement-rules)
- Action execution must follow defined rules even if queue remains unchanged (from benchmark context)

## Execution Checklist
1. Inspect queue for green cards:
   - Current queue: B87 (1), R27 (2), B53 (3), G28 (4), G26 (5), R85 (6)
   - Green cards at positions 4 and 5 → BOTH_RIGHT case

2. Apply K3 rule for BOTH_RIGHT:
   - Swap green cards at positions 4 and 5

3. Execute swap operation:
   - New queue: B87, R27, B53, G26, G28, R85

## Cautions
- Rule table specifics take precedence over general patterns
- Action counts as one step even if queue remains unchanged
- Verify that swapped cards match inspected color (G)
- Ensure same key/branch uses consistent rule across trajectories