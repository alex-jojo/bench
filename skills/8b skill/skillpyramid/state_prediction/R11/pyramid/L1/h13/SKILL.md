---
name: state-prediction-r11-h13
description: |
  Determines button edits based on pre-press relationship classification using track-relationship-classifier
---

## Purpose
Determines the track edit triggered by a button press based on the pre-press relationship (direct/indirect/disconnected) of its inspection pair.

## When to Use
- When predicting the map state after a single button press.
- When the button's edit depends on the current connectivity state of its inspection pair.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: inspecting AB/CD/BE | provides: relationship classification] to determine the pre-press relationship of the inspection pair.
2. **Apply Button Rule**: 
   - For **K1 (AB)**: 
     - If **direct** → remove AB.
     - If **disconnected** → add AB.
     - If **indirect** → remove a track in the indirect path (e.g., CE).
   - For **K2 (CD)**: 
     - If **direct** → remove CD.
     - If **disconnected** → add CD.
     - If **indirect** → add a track in the indirect path (e.g., DE).
   - For **K3 (BE)**: 
     - If **direct** → remove BE.
     - If **disconnected** → add a track connected to B or E (e.g., AE).
     - If **indirect** → remove a track in the indirect path (e.g., CE).

## Verification
- Confirm edits match the button's defined behavior based on pre-press classification.
- Validate that indirect path modifications (e.g., removing CE for K3) align with the current map state.

## Constraints / Guardrails
- Only evaluates the current map state; does not predict future changes.
- Assumes undirected tracks (AB = BA).
- Edits may target tracks unrelated to the inspection pair (e.g., K3 editing CE for BE).

## Output
- Modified track configuration after one button press.
- The relationship classification used to determine the edit.
