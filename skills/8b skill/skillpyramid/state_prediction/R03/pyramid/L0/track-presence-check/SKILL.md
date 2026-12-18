---
name: track-presence-check
description: |
  Determines track presence between stations to classify pre-press relationships (direct/indirect/disconnected).
---

### Skill: Track Presence Check

**Purpose**  
Identify whether a direct track exists between two stations, forming the foundation for relationship classification (direct/indirect/disconnected).

**When to Use**  
- Before pressing a button to determine the initial state of the inspection pair's track.  
- When analyzing connectivity based on the current map state.  

**Inputs / Expected Context**  
- The current track map (set of present tracks).  
- The inspection pair (e.g., AB, CD, BE).  

**Workflow**  
1. Check if the track corresponding to the inspection pair (e.g., AB) is present in the map.  
2. If present → **Direct** relationship.  
3. If absent:  
   a. Check for indirect paths via other tracks.  
   b. If indirect paths exist → **Indirect** relationship.  
   c. If no paths exist → **Disconnected** relationship.  

**Verification**  
- Confirm the presence/absence of the inspection pair's track in the map.  
- Validate indirect paths using the current track configuration.  

**Constraints / Guardrails**  
- Evaluates both direct track presence and indirect connectivity to classify relationships.  
- Assumes the map state is accurate and up-to-date.  

**Output**  
- **Direct**: Track exists (e.g., AB is present).  
- **Indirect**: Track absent but connected via other tracks (e.g., AB absent but A→D→B exists).  
- **Disconnected**: Track absent and no alternative paths exist.

[reuse skill: track-presence-check | when: track presence analysis | provides: direct/indirect/disconnected classification]
