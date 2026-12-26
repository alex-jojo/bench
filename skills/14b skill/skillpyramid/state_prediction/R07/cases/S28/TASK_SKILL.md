# Predict Track Edit After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, K3) by analyzing the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Determine the pre-press relationship state (direct/indirect/disconnected) of the inspection pair
3. Apply the rule table's edit for [button][relationship] to modify the track map

## Retrieved Lessons
- For K2 (CD pair): 
  - If relationship is **indirect**, remove a track in the indirect path (e.g., AD in this case)
  - If relationship is **disconnected**, add a track to create connectivity (e.g., BE or DE)
  - If relationship is **direct**, remove the CD track

## Execution Checklist
1. Confirm current track map: AB, AD, AE, BC, BD, BE, CE, DE
2. Identify inspection pair for K2: CD
3. Check connectivity between C and D:
   - No direct CD track
   - Indirect path exists (C-B-D)
4. Apply rule for K2 with indirect relationship: Remove AD
5. Update track map by removing AD

## Cautions
- Rule targets (like AD) may vary depending on the current track configuration
- Always verify the pre-press relationship state before applying edits
- Assume consistent button-relationship mapping across states unless feedback indicates otherwise

Current observations and environment feedback always override this skill.