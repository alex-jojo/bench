# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, given the current tracks AB, AC, AD, AE, BD. Determine the pre-press relationship of AB and apply the corresponding edit.

## Possible Strategies
1. Classify the pre-press relationship of AB (direct/indirect/disconnected).
2. Apply the edit for K1 based on the classification:
   - If direct: Remove the track AB.
   - If indirect: Remove a track connected to A (e.g., AC).
   - If disconnected: Add the track AB.

## Retrieved Lessons
- **K1 (AB):** When the pair is *direct* (AB present), the edit removes the track AB. When *indirect* (connected via other stations), the edit removes a track connected to A (e.g., AC). When *disconnected*, the edit adds AB.
- **Current Tracks:** AB, AC, AD, AE, BD → AB is directly connected, so the relationship is *direct*.

## Execution Checklist
- **Classify AB's relationship:** AB is directly connected (track exists), so relationship is *direct*.
- **Apply edit for K1:** Remove track AB.
- **Final Tracks:** AC, AD, AE, BD.

## Cautions
- Button actions depend on pre-press relationships; verify track existence before edits.
- The same button and relationship always select the same edit, so consistency is critical.
- If the relationship classification is ambiguous, recheck the current track state.