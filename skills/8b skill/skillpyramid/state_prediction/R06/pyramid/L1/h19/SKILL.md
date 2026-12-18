---
name: state-prediction-r06-h19
description: |
  Skill: Button Press Toggle Rule with Connectivity Check
---

### Skill: Button Press Toggle Rule with Connectivity Check  
**Supported Rule**: Pressing a button toggles the presence of the track between its inspection pair's stations, based on pre-press connectivity.  
**Applicability**:  
- **Direct Relationship**: If the inspection pair's track exists before the press, the relationship is *direct*; pressing the button removes it.  
- **Disconnected Relationship**: If the inspection pair's track does not exist before the press, the relationship is *disconnected*; pressing the button adds it.  
- **Indirect Relationship**: If stations are connected via other tracks but no direct track exists, the relationship is *indirect*; pressing the button adds the direct track.  

**Unresolved Cases**:  
- **Inconsistent Trajectory Data**: In some steps (e.g., step 1 of trajectory H19), the after-state tracks do not align with the expected toggle (e.g., pressing K2 should add CD, but DE is added instead). This may indicate an error in the trajectory or an unaccounted rule.  
- **Indirect Effects**: The trajectory suggests some button presses indirectly alter other tracks (e.g., adding DE via K2), which contradicts the toggle rule. However, the majority of steps support the toggle rule, and these anomalies may represent edge cases or typos.  

**Evidence from Trajectory**:  
- **Step 3 (K1: AB)**: Before press, AB is absent (disconnected). After press, AB is added.  
- **Step 7 (K2: CD)**: Before press, CD is present (direct). After press, CD is removed.  
- **Step 8 (K1: AB)**: Before press, AB is present (direct). After press, AB is removed.  

**Workflow Integration**:  
1. [reuse skill: track-presence-connectivity-check | when: pre-press state | provides: direct/indirect/disconnected]  
2. If relationship is *direct* → toggle track (remove).  
3. If relationship is *disconnected* or *indirect* → toggle track (add).  

This skill assumes the toggle rule applies unless contradicted by explicit evidence.
