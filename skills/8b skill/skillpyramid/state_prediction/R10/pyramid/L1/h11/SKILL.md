---
name: button-edit-rules
description: |
  Defines button press effects based on pre-press relationship determined by track presence check
---

## Purpose
Establishes button press effects (add/remove tracks) based on pre-press relationship classifications from track-presence-check.

## When to Use
When determining track modifications for K1 (AB), K2 (CD), or K3 (BE) based on initial map state.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, BE)
- Pre-press relationship classification (direct/disconnected)

## Workflow
1. [reuse skill: track-presence-check | when: initial state | provides: direct/disconnected classification]
2. Apply button-specific rules:
   - **K1 (AB):** 
     - If direct → remove AB
     - If disconnected → add AB
   - **K2 (CD):** 
     - If direct → remove CD
     - If disconnected → add CD
   - **K3 (BE):** 
     - If direct → remove BE
     - If disconnected → add BE

## Verification
- Confirm track-presence-check returns "disconnected" for AB, CD, BE in initial state
- Validate button effects align with trajectory observations (e.g., K2 removes CD when present)

## Constraints / Guardrails
- Only applies to initial map state
- Assumes inspection pairs are AB, CD, or BE
- Does not handle indirect relationships

## Output
- Track modification action (add/remove) for each button based on pre-press relationship
