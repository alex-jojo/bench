# Track Toggle Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for station network track toggling based on button press and inspection pair relationships

## Possible Strategies
1. Identify the inspection pair for the pressed button (K1: AB, K2: CD, K3: BE)
2. Determine if the pair's track exists in the current state
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the pair's connectivity state before the press (direct, indirect, disconnected)

## Retrieved Lessons
- From state-prediction-r06-h17: Buttons toggle tracks between their inspection pair stations (AB for K1)
- From state-prediction-r06-h02: K1's effect may vary based on state context but follows consistent toggle logic
- From state-prediction-r06-h04: K1 adds tracks not directly related to AB when the pair is indirectly connected

## Execution Checklist
1. Confirm current tracks: AC, AD, BC, BD, DE
2. Identify K1's inspection pair: AB
3. Check if AB track exists in current state: No
4. Toggle AB track: Add AB
5. Classify AB pair before press: 
   - No direct AB track
   - A connected to D and C
   - B connected to D and C
   - Indirect connection through D/C
6. Final track configuration: AC, AD, BC, BD, DE, AB

## Cautions
- Some retrieved skills show K1 affecting CD in specific states, but this instance requires consistent AB toggling
- Same button may have different effects based on initial state (as noted in state-prediction-r06-h02)
- Verify existing tracks before toggling to avoid conflicts

Current observations and environment feedback always override this skill.