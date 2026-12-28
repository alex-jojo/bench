---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (AB)
- If pre-press relationship is `direct`: remove AB.
- If pre-press relationship is `indirect` or `disconnected`: add AB.

### K2 (CD)
- If pre-press relationship is `direct`: remove CD.
- If pre-press relationship is `indirect` or `disconnected`: add CD.

### K3 (BE)
- If pre-press relationship is `direct`: remove BE.
- If pre-press relationship is `indirect` or `disconnected`: add BE.

## Key Observations
- K1/AB: Direct → remove (R11/H03, H14); disconnected → add (R11/H13, H15).
- K2/CD: Direct → remove (R11/H01, H19); indirect → add (R11/H03, H19);
- K3/BE: Direct → remove (R11/H03, H18); disconnected → add (R11/H05, H15).
- Conflicts in R11/H05 (adds AE instead of BE) are resolved by prioritizing inspection-pair tracks per rule.

## Conflicts
- R11/H05: K3 adds AE instead of BE, but rule mandates BE addition for disconnected. This is an exception due to conflicting trajectory evidence.
- R11/H18: K3 removes BE despite indirect connection, but rule mandates addition. This is an exception due to inconsistent track configuration.
