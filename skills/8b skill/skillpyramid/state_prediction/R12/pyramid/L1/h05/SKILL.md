---
name: state-prediction-r12-h05
description: |
  Evaluates button effects and connectivity classifications using track-relationship-checker for station relationship classification
---

### Skill: Button Effects and Connectivity Classification

**Purpose**  
Determine station relationships (direct/indirect/disconnected) before and after button presses, using track-relationship-checker for classification.

**When to Use**  
- When assessing connectivity changes from button presses  
- When verifying track toggle effects on station relationships  

**Inputs / Expected Context**  
- Current map state (set of existing tracks)  
- Inspection pairs (AB, CD, BE) from inspection_pairs  
- Button action (K1, K2, K3) to toggle specific tracks  

**Workflow**  
1. **Pre-Press Check**:  
   [reuse skill: track-relationship-checker | when: pre-press | provides: relationship check]  
   Classify inspection pairs (AB, CD, BE) based on current map state.  
   - K1 (AB): Direct if track exists, indirect if connected via other tracks, otherwise disconnected.  
   - K2 (CD): Direct if track exists, indirect if connected via other tracks, otherwise disconnected.  
   - K3 (BE): Direct if track exists, indirect if connected via other tracks, otherwise disconnected.  

2. **Button Press**:  
   Toggle the track for the inspected pair:  
   - K1: Toggle AB  
   - K2: Toggle CD  
   - K3: Toggle BE  
   (Note: Track additions/removals may affect indirect connections.)  

3. **Post-Press Check**:  
   [reuse skill: track-relationship-checker | when: post-press | provides: relationship check]  
   Re-evaluate inspection pairs after track changes to confirm new classifications.  

**Verification**  
- Confirm classifications match the current map state and inspection pairs.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Requires a complete and accurate map state for reliable classification.  
- Relies on track-relationship-checker for relationship determination.  
- Does not account for untested interactions between button presses.  

**Output**  
- Pre-press classifications (direct, indirect, disconnected) for AB, CD, BE.  
- Post-press classifications after track toggles.  
- Updated map state reflecting track changes.
