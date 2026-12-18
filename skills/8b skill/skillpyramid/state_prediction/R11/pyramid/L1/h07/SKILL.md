---
name: state-prediction-r11-h07
description: |
  Applies button action rules to toggle tracks based on pre-press relationship classification
---

## Purpose
Executes button action rules to toggle tracks in inspection pairs, using pre-press relationship classification to validate actions.

## When to Use
- When applying button actions (K1-K3) to modify track configurations.
- After classifying the pre-press relationship of an inspection pair.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).
- Pre-press relationship classification (direct/indirect/disconnected).

## Workflow
1. [reuse skill: track-relationship-classifier | when: pre-press classification | provides: relationship type]  
   - Classify the inspection pair's relationship as **direct**, **indirect**, or **disconnected** based on current track configuration.  
2. Toggle the track in the inspection pair:  
   - If the track is absent (direct or indirect), add it.  
   - If the track is present (direct), remove it.  

## Verification
- Confirm track state changes match the button's toggle rule.  
- Validate that classifications influence correct track modifications.  

## Constraints / Guardrails
- Only toggles the inspection pair's track; does not modify unrelated tracks.  
- Assumes undirected tracks (AB = BA).  
- Requires accurate pre-press relationship classification for correct action.  

## Output
- Modified track configuration after applying the button's toggle rule.
