---
name: state-prediction-r11-h20
description: |
  Determines pre-press relationships for button inspections by reusing the track-relationship-classifier skill
---

## Purpose
Determines the pre-press relationship (direct/indirect/disconnected) between inspection pair stations by reusing the track-relationship-classifier skill.

## When to Use
- Before pressing a button to evaluate the inspection pair's relationship state.
- When analyzing track edits' impact on station connectivity.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Identify Inspection Pair**: Extract stations from the inspection pair (e.g., "AB" → A and B).
2. **Classify Relationship**: 
   [reuse skill: track-relationship-classifier | when: determining inspection pair relationship | provides: direct/indirect/disconnected classification]
3. **Document Observations**: Record pre-press classification for trajectory analysis.

## Verification
- Confirm classification matches the current map state.
- Validate that indirect paths are detected when stations are connected through other tracks.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).

## Output
- Pre-press relationship classification ("direct", "indirect", or "disconnected") for the inspection pair.
