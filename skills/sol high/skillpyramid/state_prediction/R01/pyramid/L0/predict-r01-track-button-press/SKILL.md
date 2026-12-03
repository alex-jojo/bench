---
name: predict-r01-track-button-press
description: |
  Predict the complete R01 track map after one button press by classifying the button’s assigned pair and applying the corresponding edit.
---

# Predict One R01 Track-Button Press

## Purpose
Given a pre-press map and one button, determine the selected edit and return the full resulting set of undirected tracks.

## When to Use
Use for one-press predictions in the R01 instance, where the same button and pre-press relationship always select the same edit.

## Inputs / Expected Context
- `before`: The track set for stations A through E. Treat reversed endpoints as the same track (`AB` = `BA`).
- `action`: The button to press once.
- `inspection_pairs`: `K1 → AB`, `K2 → CD`, `K3 → BE`.

## Workflow
1. Look up the button’s assigned pair and classify it on `before`:
   - **Direct:** The pair’s track is present, even if an alternate route exists.
   - **Indirect:** The pair’s track is absent, but a route through other stations connects the pair.
   - **Disconnected:** No route connects the pair. Neither station has to be isolated.
2. Select the matching edit below. Parentheses give representative evidence as episode and 1-based press number. The pooled observations cover all nine cases and agree where they overlap.
   - **K1 inspects `AB`:** Direct → remove `AB` (H01:3, H13:1); indirect → remove `CD` (H07:3, H18:4); disconnected → add `AE` (H06:4, H19:2).
   - **K2 inspects `CD`:** Direct → remove `AC` (H02:2, H09:1); indirect → add `AD` (H10:6, H15:7); disconnected → add `BC` (H04:1, H11:7, H20:6).
   - **K3 inspects `BE`:** Direct → remove `BE` (H05:8, H17:7); indirect → remove `DE` (H08:2, H14:2, H16:2); disconnected → add `BE` (H03:3, H12:1).
3. Apply that edit once to `before`. An addition makes the target present; a removal makes it absent. Leave every other track unchanged.

## Verification
- Check that the selected edit uses the relationship **before** the press. In H01 press 3, `AB` was direct despite the alternate A–D–B route; in H08 press 4, the same route made the pair indirect because `AB` was absent.
- Check that the target has the requested presence or absence and that all other tracks retain their original membership.
- To verify a recorded edit, compare consecutive maps as undirected sets: `after − before` shows additions and `before − after` shows removals. A single added or removed track identifies the edit. Reward is separate: `1` means the exact goal was reached within budget, and `0` means it was not. Both successful and failed attempts provide transition evidence.

## Constraints / Guardrails
- The inspected pair selects the relationship, not necessarily the edit target. A button does not have one state-independent edit and does not simply toggle its assigned track.
- Adding an existing track or removing an absent track leaves the map unchanged. An unchanged map alone does not identify the selected edit or show that no edit was selected.
- Do not apply the R01 edit mapping to other instances without evidence.

## Output
The complete post-press set of undirected tracks, not just the selected edit or the changed track.
