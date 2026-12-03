# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship between stations in an inspection pair (direct, indirect, disconnected) before a button press, based on the current track map and toggle rules.

## Possible Strategies
1. Verify the presence/absence of the direct track between the inspected stations (BE)
2. Evaluate indirect connectivity through existing tracks
3. Apply the toggle rule to predict post-press state

## Retrieved Lessons
- The inspection pair BE is assigned to K3, which toggles the BE track
- The current track map includes AC, AD, AE, BD, CE, DE
- Direct connections are confirmed by track presence; indirect paths require alternative routes

## Execution Checklist
- Confirm BE track is absent from current tracks
- Check for indirect paths: 
  - B connected to D (BD) and D connected to E (DE) creates B-D-E path
  - B connected to A (AD) and A connected to E (AE) creates B-A-E path
- Classify as indirect since no direct track exists but multiple indirect routes are available

## Cautions
- The classification is based solely on pre-press state
- Multiple indirect paths confirm connectivity despite absent direct track
- Post-press state will add BE track, but this skill focuses on pre-press analysis

Current observations and environment feedback always override this skill.