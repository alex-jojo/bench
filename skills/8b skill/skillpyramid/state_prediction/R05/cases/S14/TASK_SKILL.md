# Track Map Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3, focusing on the BE inspection pair's connectivity classification and track toggling effects.

## Possible Strategies
1. Verify pre-press existence of BE track in current state
2. Apply K3's toggle operation to BE track
3. Classify resulting connectivity state (direct/indirect/disconnected)

## Retrieved Lessons
- **K3 (BE) toggling rule**: Pressing K3 adds/removes the BE track directly (from state-prediction-r05-h12 and h15)
- **Relationship classification**: Direct = track exists; Indirect = connected via other tracks; Disconnected = no path (from state-prediction-r05-h07)
- **Post-press connectivity analysis**: Requires checking alternative paths after track modification

## Execution Checklist
1. **Pre-press verification**: Confirm BE track exists in current tracks ["AB", "AC", "AE", "BC", "BD", "BE", "CD"] → **BE is present** (direct connection)
2. **Apply toggle**: Pressing K3 removes BE track (as it's present)
3. **Post-press connectivity check**:
   - Remaining tracks: ["AB", "AC", "AE", "BC", "BD", "CD"]
   - Check alternative paths between B and E:
     - B → A → E (via AB and AE)
     - B → C → A → E (via BC, AC, AE)
   - **Classification**: Indirect connection exists through A

## Cautions
- Assumes consistent toggle behavior for K3 (no evidence of state-dependent variations in this case)
- Requires manual path verification after track removal
- No need to consider other tracks beyond BE for this specific prediction

Current observations and environment feedback always override this skill.