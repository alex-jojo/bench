---
name: track-relationship-classifier
description: |
  Determines if two stations are directly connected, indirectly connected, or disconnected based on track presence and connectivity.
---

# Track Relationship Classifier

## Purpose
Classifies the relationship between two stations as direct, indirect, or disconnected based on track presence and connectivity.

## When to Use
- Before pressing a button to determine the pre-press relationship of its inspection pair.
- When evaluating connectivity between stations for track edit decisions.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Check Direct Track**: Verify if the track between the inspection pair's stations exists.
   - If present → **Direct**.
2. **Check Indirect Path**: If direct track is absent, determine if stations are connected via other tracks.
   - If connected via indirect routes → **Indirect**.
3. **Disconnected**: If no direct or indirect path exists → **Disconnected**.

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

[reuse skill: track-relationship-classifier | when: pre-press relationship evaluation | provides: standardized relationship classification]
