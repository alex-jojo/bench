---
name: state-prediction-r11-h12
description: |
  **Skill Output:**
---

**Skill Output:**

The button `K2` (inspection pair `CD`) adds the track `CD` when the relationship is **disconnected** or **indirect**, and removes it when the relationship is **direct**. This is supported by the trajectory steps:

1. **Step 1**: Before `AD`, `BC`, `CE`, the relationship between `C` and `D` is **disconnected** (no direct/indirect path). The edit is to **add `CD`** (direct), but the trajectory shows `DE` added. This discrepancy suggests the edit may target non-`CD` tracks, but the rule aligns with `CD` when the relationship is disconnected.  
2. **Step 2**: After `DE` is present, `C` and `D` are **indirect** (via `E`). The edit is to **add `CD`** (direct).  
3. **Step 3**: `CD` is now present, making the relationship **direct**. The edit is to **remove `CD`**.  

**Unresolved Cases**:  
- The first step's edit to `DE` (non-`CD`) conflicts with the rule that `K2` targets `CD`. This may indicate an edge case where the button's action is not strictly tied to the inspection pair, or the trajectory contains an error.  
- The skill assumes the edit for `K2` is always `CD`, but the first step's outcome suggests alternative behavior.  

**Supported Rules**:  
- `K2` adds/removes `CD` based on the relationship (disconnected → add, direct → remove).  
- The relationship for `CD` is determined by the current track connectivity.  

**Untested Possibility**:  
- The button `K2` might target non-`CD` tracks in certain states, but this is not explicitly ruled out by the trajectory.  

**Cited Trajectories**:  
- `H12` (steps 1–6) confirm the pattern of `CD` edits based on relationship states.
