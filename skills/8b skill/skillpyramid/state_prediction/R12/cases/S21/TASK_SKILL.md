# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing the inspection pair relationship and applying toggle rules.

## Possible Strategies
1. Identify the inspection pair (AB for K1)
2. Determine the pre-press relationship (direct/indirect/disconnected)
3. Apply the toggle operation based on the relationship
4. Predict the resulting track configuration

## Retrieved Lessons
- **K1 (AB) Toggle Rule:** Pressing K1 toggles the AB track. If AB exists (direct relationship), it is removed. If absent (disconnected/indirect), it is added.
- **Pre-Press Relationship Check:** The relationship is determined by the current track state. With AB present in the initial observation, the relationship is direct.
- **Track Toggle Mechanism:** The button press removes the direct track (AB) when it exists, as confirmed by trajectory H09 and H12.

## Execution Checklist
- **Current Tracks:** AB, AC, AD, AE, BD, BE, CE, DE
- **Button Press:** K1 (targets AB)
- **Pre-Press Relationship:** Direct (AB exists)
- **Edit Operation:** Remove AB track
- **Post-Press Tracks:** AC, AD, AE, BD, BE, CE, DE

## Cautions
- Assumes consistent toggle behavior for K1 when AB is direct
- Requires accurate pre-press state assessment
- No evidence of secondary track effects for K1 in this configuration

Current observations and environment feedback always override this skill.