# Predict a Relationship-Conditioned Track Edit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given the `before` track set, one button in `action`, and its assigned pair in `inspection_pairs`, predict the complete set of tracks after one press. Tracks are undirected: AB and BA represent the same edge.

## Possible Strategies
Classify the assigned pair on the starting map, then use the button and that classification together to select the edit. Prefer an explicit rule or an evidence-backed lookup for the current instance. If no lookup is available, compare recorded transitions from the same instance. Apply the supported edit once and preserve every other track.

## Retrieved Lessons
The detailed `predict-r01-track-button-press` skill supplies all nine edits for the matching R01 instance, including the K1 indirect edit that was unresolved in the preliminary framework:

- **K1 inspects AB:** Direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** Direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** Direct → remove BE; indirect → remove DE; disconnected → add BE.

When checking recorded transitions, classify the inspected pair on each transition’s own pre-press map. A track present only afterward identifies an addition; a track present only beforehand identifies a removal. Both successful and unsuccessful attempts can provide transition evidence. The score alone says only whether the attempt reached its goal within budget.

## Execution Checklist
1. Normalize each track by putting its endpoints in alphabetical order and treating the map as a set. Look up the pair assigned to the requested button.
2. Check whether the pair’s edge is present in `before`. If present, classify it as **direct**, even if another route exists. Otherwise, check reachability: classify it as **indirect** if a route exists and **disconnected** if none exists.
3. Resolve the edit for that button and relationship using evidence from the current instance. An addition makes the target present; a removal makes it absent. If the evidence permits more than one resulting map, state what is missing rather than guessing.
4. Verify that the target has the required presence or absence and that every other track retains its original membership. Return all resulting tracks, not just the edit.
5. Use the supplied observation as a cross-check: K1 inspects AB. AB is absent, but A–C–B connects the stations, so the relationship is indirect. The matching R01 edit removes CD, leaving AC, AD, AE, BC, BD, and DE.

## Cautions
The inspected pair need not be the edited track, and the same button can select different edits in different states. Adding an existing track or removing an absent track leaves the map unchanged, so an unchanged transition alone does not identify the edit. Do not carry the R01 lookup into another instance without evidence.

Current observations and environment feedback always override this skill.