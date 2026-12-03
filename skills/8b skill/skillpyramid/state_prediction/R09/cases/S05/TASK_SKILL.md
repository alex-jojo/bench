# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after a button press and classify the connectivity state of an inspection pair before the press.

## Possible Strategies
1. Confirm pre-press existence of the inspection pair track (BE for K3)
2. Verify alternative connectivity paths between stations using existing tracks
3. Classify the pair as direct/indirect/disconnected based on pre-press state

## Retrieved Lessons
- The inspection pair BE is assigned to K3, which toggles the BE track
- Current tracks include AB, AC, AD, AE, BC, CE, DE
- Connectivity analysis must use pre-press state only

## Execution Checklist
- Check if BE track exists in current tracks (it does not)
- Verify alternative paths: 
  - B-A-E (AB + AE)
  - B-C-E (BC + CE)
- Classify as indirect (no direct track but multiple indirect paths exist)

## Cautions
- Classification is strictly based on pre-press state
- Ensure no post-press modifications influence the analysis
- Verify all alternative paths using existing tracks only

Current observations and environment feedback always override this skill.