---
name: state-prediction-r03-h12
description: |
  Skill: Track Toggle and Connectivity Classification with reused track toggle mechanism
---

### Skill: Track Toggle and Connectivity Classification

**Supported Rules:**  
- **Track Toggle:** [reuse skill: track-toggle-mechanism | when: button press | provides: track toggle]  
- **Relationship Classification:**  
  - **Direct:** The track exists between the two stations.  
  - **Indirect:** The stations are connected via other tracks (e.g., A-B-D-C).  
  - **Disconnected:** No route exists between the stations (e.g., C and D with no shared path).  

**Applicability:**  
- The toggle rule applies to all buttons (K1-K3) regardless of the current state.  
- Connectivity depends on the entire track configuration, not just the inspected pair.  

**Unresolved Cases:**  
- **Indirect vs. Disconnected:** If the inspected pair’s track is absent, the stations might still be connected via other routes (indirect) or disconnected. This requires analyzing the full network.  
- **Ambiguous States:** A single button press may affect multiple routes (e.g., adding a track that creates indirect connections).  

**Evidence from Trajectory H12:**  
- **K3 (BE):** Initially present (direct), then removed (disconnected).  
- **K2 (CD):** Initially absent (disconnected), then added (direct).  
- **K1 (AB):** Initially present (direct), then removed (disconnected).  

**Example:**  
In trajectory H12, pressing **K2 (CD)** when CD was absent added it (direct), enabling new connections (e.g., C-D-E). Pressing **K3 (BE)** when BE was absent added it (direct), but the network remained connected via other tracks.  

**Limitations:**  
- Cannot infer relationships without inspecting the full network.  
- A single button press may indirectly affect multiple routes (e.g., adding CD might connect C to D, but also enable paths like C-D-E).  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press | provides: track toggle]  
2. Analyze the updated track state to classify the relationship (direct, indirect, disconnected).  

This skill applies to all button presses in the instance, using the toggle rule and network connectivity analysis.
