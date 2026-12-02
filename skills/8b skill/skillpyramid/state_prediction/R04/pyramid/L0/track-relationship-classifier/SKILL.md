---
name: track-relationship-classifier
description: |
  Classifies station pairs as direct, indirect, or disconnected based on track presence and connectivity
---

# Track Relationship Classifier

## Purpose
Determines the relationship between station pairs (direct, indirect, or disconnected) based on the current track configuration.

## When to Use
- Before pressing a button to evaluate the relationship of its assigned pair
- When analyzing connectivity between stations in the current map state

## Inputs / Expected Context
- Current track configuration (presence/absence of tracks)
- Inspection_pairs mapping (button → station pair)
- Map topology (station connections via tracks)

## Workflow
1. **Check Direct Connection**: If the track between the assigned pair exists → classify as **direct**.
2. **Check Indirect Path**: If the track is absent, determine if stations are connected via other tracks:
   - **Indirect** if a route exists through other stations
   - **Disconnected** if no route exists
3. **Classification Result**: Output **direct**, **indirect**, or **disconnected** based on the above criteria.

## Verification
- Confirm track presence/absence matches inspection_pairs
- Validate connectivity using existing tracks (e.g., A-B via C-D-E)
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)
- Disconnected states occur when no direct or indirect path exists
- Does not account for button effects (toggling) or future state changes

## Output
- **direct**: Track exists between assigned pair
- **indirect**: No direct track but stations are connected via other tracks
- **disconnected**: No direct or indirect path exists
