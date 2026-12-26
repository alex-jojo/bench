---
name: state-prediction-p09-h06
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### Glyph g1
**Evidence**: Clicking button D (g1) when it was 0 flipped it to 1. No other cells changed.  
**Rule**: Clicking a g1 button toggles its own state (0 → 1 or 1 → 0). Neighbors remain unchanged.  
**Application**: When a g1 cell is clicked, its value flips. No neighbor updates are applied.

#### Glyph g2
**Evidence**: Clicking button A (g2) when it was 1 flipped it to 0. No other cells changed.  
**Rule**: Clicking a g2 button toggles its own state. Neighbors remain unchanged.  
**Application**: When a g2 cell is clicked, its value flips. No neighbor updates are applied.

#### Glyph g3
**Evidence**: Clicking buttons G and H (both g3) toggled their states (0 → 1 and 1 → 0, respectively). No other cells changed.  
**Rule**: Clicking a g3 button toggles its own state. Neighbors remain unchanged.  
**Application**: When a g3 cell is clicked, its value flips. No neighbor updates are applied.

#### Summary
All three glyphs (g1, g2, g3) share the same transition rule: clicking a cell toggles its own value (0 ↔ 1) without affecting neighbors. This is supported by the trajectory H06, where every click only altered the clicked cell. No evidence of neighbor interactions or conditional rules (e.g., based on clicked cell value) was observed in this instance. The rules apply universally across glyphs and are independent of the goal or remaining clicks.
