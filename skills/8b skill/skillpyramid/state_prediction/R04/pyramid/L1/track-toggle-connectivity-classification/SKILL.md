---
name: track-toggle-connectivity-classification
description: |
  Determines station relationship (direct/indirect/disconnected) before a track toggle by reusing track relationship classification logic
---

# Track Toggle Connectivity Classification

## Purpose
Classifies station pairs as direct, indirect, or disconnected before a button press by reusing standardized relationship analysis

## When to Use
- Before pressing any button in the same instance
- When determining the relationship between stations assigned to a button (from inspection_pairs)

## Inputs / Expected Context
- Current track configuration (presence/absence of tracks)
- Inspection_pairs mapping (button → station pair)
- Map topology (station connections via tracks)

## Workflow
1. [reuse skill: track-relationship-classifier | when: classification needed | provides: direct/indirect/disconnected]
2. Use the classification result to determine pre-toggle relationship state

## Verification
- Confirm track presence/absence matches inspection_pairs
- Validate connectivity using existing tracks (e.g., A-B via C-D-E)
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)
- Disconnected states occur when no direct or indirect path exists
- Button effects (toggling) are applied after classification

## Output
- **direct**: Track exists between assigned pair
- **indirect**: No direct track but stations are connected via other tracks
- **disconnected**: No direct or indirect path exists
