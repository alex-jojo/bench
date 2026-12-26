---
name: state-prediction-r12-h13
description: |
  Determines station relationship classification by reusing track-relationship-checker for connectivity analysis
---

### Skill: Track Relationship Classification

**Purpose**  
Evaluate station relationships (direct/indirect/disconnected) using the track-relationship-checker skill for comprehensive connectivity analysis.

**When to Use**  
- When assessing station relationships before a button press  
- When determining classification based on inspection pairs and map state  

**Inputs / Expected Context**  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  

**Workflow**  
1. [reuse skill: track-relationship-checker | when: inspection pair and map state | provides: direct/indirect/disconnected classification]  
2. Return the classification result from the track-relationship-checker skill  

**Verification**  
- Confirm the classification matches the current map state and inspection pair  
- Validate that indirect paths are evaluated through all possible intermediate stations  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA)  
- Relies on track-relationship-checker for full connectivity analysis  
- Requires a complete and accurate map state for reliable classification  

**Output**  
- "direct" if stations are directly connected  
- "indirect" if connected via other tracks  
- "disconnected" if no route exists
