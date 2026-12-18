---
name: state-prediction-r01-h17
description: |
  Determines button press effects using pre-press relationship checks
---

### Skill: Button Press Effects Based on Pre-Press Relationship

**Purpose**  
Applies toggle actions to tracks based on pre-press relationship classifications (direct/indirect/disconnected) for inspection pairs.

**When to Use**  
- When handling button presses that modify track presence for inspection pairs (AB, CD, BE).  
- After classifying the pre-press relationship via `track-presence-and-connectivity-checker`.  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AB", "AC", "CD", "DE"])  
- Inspection pair (e.g., AB, CD, BE)  
- Pre-press relationship classification (direct/indirect/disconnected) from `track-presence-and-connectivity-checker`  

**Workflow**  
1. [reuse skill: track-presence-and-connectivity-checker | when: pre-press evaluation | provides: direct/indirect/disconnected classification]  
2. Apply button press effect based on classification:  
   - **For K1 (AB):**  
     - If **direct** (track AB exists) → Remove AB  
     - If **disconnected** (no track AB and no indirect route) → Add AB  
   - **For K2 (CD):**  
     - If **direct** (track CD exists) → Remove CD  
     - If **disconnected** → Add CD  
   - **For K3 (BE):**  
     - If **indirect** (connected via other stations) → Add BE  
     - If **disconnected** → Add BE  

**Unresolved Cases:**  
- **Indirect → Disconnected transitions:** Trajectory H17 shows pressing K3 (BE) when BE is **indirect** (via D) adds BE, connecting B and E directly. However, the after-state in H17’s first step removes DE, which is unrelated to the inspection pair, suggesting potential inconsistencies in the data.  

**Observations from Trajectory H17:**  
- Pressing **K3 (BE)** when BE is **indirect** (via D) adds BE.  
- Pressing **K1 (AB)** when AB is **direct** removes AB.  
- Pressing **K2 (CD)** when CD is **direct** removes CD.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails**  
- Requires accurate pre-press relationship classification from `track-presence-and-connectivity-checker`.  
- Cannot handle unresolved side effects (e.g., DE removal in H17) without additional rules.  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- Modified track configuration after applying the button press effect.
