---
name: state-prediction-r11-h03
description: |
  Determines pre-press relationships using track-relationship-classifier for consistency
---

# Track Toggle and Connectivity Classification

## Purpose
Classifies the relationship between inspection pair stations as direct, indirect, or disconnected before a button press, using the track-relationship-classifier skill for standardized evaluation.

## When to Use
- Before pressing any button to determine the pre-press relationship of its inspection pair.
- When evaluating connectivity between stations for track edit decisions.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. [reuse skill: track-relationship-classifier | when: pre-press classification | provides: relationship type]
   - Classifies relationship based on track presence and connectivity without modifying the map.
   - Handles all three cases: direct (track exists), indirect (connected via other tracks), or disconnected (no path exists).

## Verification
- Confirm classification matches the current map state.
- Validate that indirect paths are detected when stations are connected through other tracks.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).

## Output
- "direct" if the inspection pair's track exists.
- "indirect" if stations are connected via other tracks but the direct track is absent.
- "disconnected" if no path exists between the stations.
