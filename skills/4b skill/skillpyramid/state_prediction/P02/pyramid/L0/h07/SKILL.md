---
name: state-prediction-p02-h07
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Rules for g1, g2, and g3:**
- **Clicking a cell toggles its value (0 → 1 or 1 → 0).**
- **Neighbors are unaffected** (no changes to adjacent cells, regardless of their original values or the clicked cell's value).

---

#### **Supporting Evidence:**
1. **g1:**
   - **Click A (0 → 1):** Flips A from 0 to 1. Neighbors (B, D) remain unchanged.
   - **Click H (0 → 1):** Flips H from 0 to 1. Neighbors (G, I, E) remain unchanged.
   - **Click H again (1 → 0):** Flips H from 1 to 0. Neighbors (G, I, E) remain unchanged.

2. **g2:**
   - **Click C (1 → 0):** Flips C from 1 to 0. Neighbors (B, F) remain unchanged.
   - **Click E (0 → 1):** Flips E from 0 to 1. Neighbors (B, D, F, H) remain unchanged.

3. **g3:**
   - **Click B (1 → 0):** Flips B from 1 to 0. Neighbors (A, C, D) remain unchanged.
   - **Click I (0 → 1):** Flips I from 0 to 1. Neighbor (H) remains unchanged.

---

#### **Application Procedure:**
1. **Identify the clicked cell's glyph.**
2. **Toggle the clicked cell's value (0 ↔ 1).**
3. **Leave all neighboring cells unchanged.**
4. **Repeat for subsequent clicks, applying the same rule.**

---

#### **Unresolved Cases:**
- The rules do not account for board boundaries (e.g., edge or corner cells). However, the provided trajectory shows that even edge/corner clicks (e.g., A, I, H) follow the same rule, so the rule applies universally.
- The rules are consistent across all glyphs, suggesting a unified mechanism for all glyphs. No evidence contradicts this.
