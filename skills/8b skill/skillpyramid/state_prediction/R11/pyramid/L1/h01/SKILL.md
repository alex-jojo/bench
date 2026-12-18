---
name: state-prediction-r11-h01
description: |
  Applies track map edit rules using the track-relationship-classifier to determine pre-press relationships for inspection pairs.
---

# Track Map Edit Rules with Relationship Classification

## Purpose
Executes track map edit operations based on inspection pairs, using the track-relationship-classifier to determine pre-press relationships before applying button presses.

## When to Use
- When applying button presses to toggle track presence.
- When evaluating the pre-press relationship of an inspection pair (AB, CD, BE).

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Determine Pre-Press Relationship**:  
   [reuse skill: track-relationship-classifier | when: inspection pair AB | provides: direct/indirect/disconnected classification]  
   [reuse skill: track-relationship-classifier | when: inspection pair CD | provides: direct/indirect/disconnected classification]  
   [reuse skill: track-relationship-classifier | when: inspection pair BE | provides: direct/indirect/disconnected classification]  

2. **Apply Button Press**:  
   - **K1 (AB)**: Toggle the presence of the AB track.  
   - **K2 (CD)**: Toggle the presence of the CD track.  
   - **K3 (BE)**: Toggle the presence of the BE track.  

3. **Post-Press Update**:  
   Recompute relationships using the classifier after edits.  

## Verification
- Confirm pre-press classification matches the classifier's output.  
- Validate that track toggles correctly affect the map state.  

## Constraints / Guardrails
- Only evaluates current map state; does not predict future changes.  
- Assumes undirected tracks (AB = BA).  
- Delegates relationship classification to track-relationship-classifier.  

## Output
- Updated track configuration after button press.  
- Pre-press relationship classification (direct/indirect/disconnected) for the inspection pair.
