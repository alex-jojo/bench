# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (station pair AB) based on the pre-press relationship and the rule for K1.

## Possible Strategies
1. Analyze the current tracks to determine the pre-press relationship of AB (direct/indirect/disconnected).
2. Apply the rule for K1 based on the relationship to modify the track map.
3. Verify the resulting track map after the edit.

## Retrieved Lessons
- **K1 (AB):** When the relationship is indirect, the edit is to remove a track connected to the second station (B). 
- **K2 (CD):** When the relationship is direct, the edit is to remove a track connected to the second station (D).
- **K3 (BE):** When the relationship is disconnected, the edit is to add a track connected to the second station (E).

## Execution Checklist
1. **Classify AB's relationship:** 
   - Check if AB is directly connected (present in tracks). 
   - If not, check if they are indirectly connected via other stations (e.g., A-C-B, A-D-B). 
   - If neither, classify as disconnected.
2. **Determine the edit for K1:**
   - If the relationship is **direct**, remove the track AB.
   - If the relationship is **indirect**, remove a track connected to B (e.g., BD or BC).
   - If the relationship is **disconnected**, add a track connected to B (e.g., BE or BD).
3. **Apply the edit:**
   - Remove or add the identified track based on the relationship.
   - Ensure the resulting track map reflects the edit.

## Cautions
- The same button and relationship always select the same edit.
- Verify the relationship classification before applying the edit.
- The action can affect connectivity, so recheck the relationship after the edit if necessary.
- Current observations and environment feedback always override this skill.