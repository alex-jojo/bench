# Queue Rearrangement for K3 (R) SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color R) when the two R cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the positions of both R cards in the current queue
2. Apply the K3-specific SPLIT rearrangement rule
3. Compute the new queue state based on the rule

## Retrieved Lessons
- **key-driven-color-configuration-rearrangement**: Provides the general framework for key-based color configuration analysis
- **state-prediction-q10-h04**: Confirms that for K3 (R) SPLIT, the left red card is swapped with position 5 and the right red card is swapped with position 3
- **state-prediction-q10-h10**: Shows that in SPLIT cases, the left red card moves to position 3 and the right red card moves to position 1

## Execution Checklist
1. **Identify R card positions** in the current queue:
   - Current queue: B15, R82, B80, G85, R7, G27
   - R cards at positions 2 (R82) and 5 (R7) → SPLIT configuration

2. **Apply K3 SPLIT rule**:
   - Swap left red card (position 2) with position 5
   - Swap right red card (position 5) with position 3

3. **Compute new queue**:
   - Original positions: [B15, R82, B80, G85, R7, G27]
   - After swaps:
     - Position 2 (R82) ↔ Position 5 (R7)
     - Position 5 (R7) ↔ Position 3 (B80)
   - Final queue: [B15, R7, R82, G85, B80, G27]

## Cautions
- The rule for K3 SPLIT may vary slightly between trajectories, but the same key and branch use consistent rules
- Ensure the SPLIT configuration is correctly identified before applying the rule
- Verify that the rule applies to the specific positions of the red cards in the current queue

Current observations and environment feedback always override this skill.