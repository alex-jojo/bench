---
name: button-press-track-toggle-and-connectivity-classification
description: |
  Determines the effect of a button press on track toggling and classifies station pairs as direct, indirect, or disconnected based on pre-press map state.
---

### Skill: Button Press Track Toggle and Connectivity Classification

**Purpose**  
Determines how a button press toggles a track between its assigned stations and classifies the connectivity state (direct, indirect, disconnected) of the pair before the press.

**When to Use**  
- When evaluating the effect of pressing a button (K1, K2, or K3) on the map.  
- When determining the connectivity classification (direct/indirect/disconnected) of an inspection pair before the press.  

**Inputs / Expected Context**  
- The current state of the map (tracks present/absent).  
- The inspection pair assigned to the button (AB for K1, CD for K2, BE for K3).  

**Workflow**  
1. **Toggle Track:** Pressing the button adds the track if absent or removes it if present.  
2. **Classify Pre-Press State:**  
   - **Direct**: Track exists between the pair.  
   - **Indirect**: No direct track, but stations are connected via other tracks.  
   - **Disconnected**: No direct or indirect path exists.  

**Verification**  
- Confirm the track's presence/absence before the press.  
- Validate connectivity via existing tracks (e.g., A-B via A-D-B or B-C-D-E).  

**Constraints / Guardrails**  
- Classification is strictly based on the **pre-press state**, not post-press outcomes.  
- Only the track assigned to the button is toggled; other tracks remain unchanged.  
- Indirect connections are determined by alternative paths, not the button's action.  

**Output**  
- The toggled track state (added/removed).  
- The classification (direct/indirect/disconnected) of the inspection pair before the press.
