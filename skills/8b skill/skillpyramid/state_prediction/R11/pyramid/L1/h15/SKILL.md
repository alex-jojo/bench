---
name: state-prediction-r11-h15
description: |
  Evaluates button press effects on track relationships by classifying pre-press states using track-relationship-classifier
---

# Button Press Effects on Track Relationships

## Purpose
Evaluates how button presses affect track relationships by leveraging the track-relationship-classifier to determine pre-press states before applying track edits.

## When to Use
- When analyzing button press effects on station connectivity.
- Before applying track modifications to ensure accurate relationship classification.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: determining pre-press relationship | provides: classification of direct/indirect/disconnected] to assess the inspection pair's relationship.
2. **Apply Button Effect**: Toggle the specified track (per inspection pair) while preserving other tracks.
3. **Validate Outcome**: Confirm the relationship change aligns with the track modification's expected impact.

## Verification
- Cross-check classifier output with manual relationship analysis.
- Ensure track toggles produce consistent relationship changes (e.g., adding BE should transition from indirect to direct).

## Constraints / Guardrails
- Relies on track-relationship-classifier's accuracy for pre-press classification.
- Assumes undirected tracks (AB = BA).
- Does not handle cascading effects beyond direct track modifications.

## Output
- Updated track configuration after applying the button press.
- Confirmed relationship classification (direct/indirect/disconnected) pre- and post-edit.
