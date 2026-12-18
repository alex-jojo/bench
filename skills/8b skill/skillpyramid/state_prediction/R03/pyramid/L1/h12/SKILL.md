---
name: state-prediction-r03-h12
description: |
  Determines pre-press relationships using track-presence-check for classification
---

### Skill: Button Relationship Analysis

**Purpose**  
Identify pre-press relationships (direct/indirect/disconnected) between inspection pairs using the track-presence-check skill.

**When to Use**  
- Before pressing a button to analyze the initial state of the inspection pair's track.  
- When evaluating connectivity based on the current map state.  

**Inputs / Expected Context**  
- The current track map (set of present tracks).  
- The inspection pair (e.g., AB, CD, BE).  

**Workflow**  
1. Reuse [reuse skill: track-presence-check | when: AB | provides: direct/indirect/disconnected] for K1 (AB).  
2. Reuse [reuse skill: track-presence-check | when: CD | provides: direct/indirect/disconnected] for K2 (CD).  
3. Reuse [reuse skill: track-presence-check | when: BE | provides: direct/indirect/disconnected] for K3 (BE).  
4. Analyze button effects based on track-presence-check results and map state changes.  

**Verification**  
- Confirm track-presence-check classifications match the current map state.  
- Validate button effects against expected relationship transitions.  

**Constraints / Guardrails**  
- Relies on track-presence-check for accurate relationship classification.  
- Assumes map state is accurate and up-to-date.  

**Output**  
- **Direct**: Track exists (e.g., AB is present).  
- **Indirect**: Track absent but connected via other tracks.  
- **Disconnected**: Track absent and no alternative paths exist.
