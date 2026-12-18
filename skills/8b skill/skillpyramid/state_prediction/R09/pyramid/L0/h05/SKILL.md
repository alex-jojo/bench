---
name: state-prediction-r09-h05
description: |
  Skill: Button Effect Based on Inspection Pair Relationship
---

### Skill: Button Effect Based on Inspection Pair Relationship

**Applicability**:  
When a button with inspection pair `X-Y` is pressed, the effect depends on the pre-press relationship between `X` and `Y`.  
- **Direct**: If `X` and `Y` are directly connected by a track, pressing the button removes the track.  
- **Indirect**: If `X` and `Y` are connected via other stations, pressing the button removes a track that disrupts the indirect path (e.g., a track connected to `X` or `Y`).  
- **Disconnected**: If `X` and `Y` are disconnected, pressing the button adds a track that connects them directly.  

**Rule Table**:  
- **K1 (AB)**:  
  - Direct → Remove `AB`.  
  - Indirect → Remove a track connected to `A` or `B` (e.g., `AE`, `BC`).  
  - Disconnected → Add `AB`.  
- **K2 (CD)**:  
  - Direct → Remove `CD`.  
  - Indirect → Remove a track connected to `C` or `D` (e.g., `BC`, `CD`, `BD`).  
  - Disconnected → Add `CD`.  
- **K3 (BE)**:  
  - Direct → Remove `BE`.  
  - Indirect → Remove a track connected to `B` or `E` (e.g., `AE`, `BC`, `BE`).  
  - Disconnected → Add `BE`.  

**Unresolved Cases**:  
- The exact track modified by a button depends on the current state, as seen in the trajectory. For example, pressing **K3 (BE)** in the initial state removes `AD` (not directly related to `B` or `E`), suggesting the rule may involve indirect path disruption.  
- The trajectory shows that pressing **K3** toggles tracks connected to `B` or `E`, but the specific target track varies based on the state.  

**Example**:  
In the initial state (`AD`, `AE`, `BC`, `CD`), pressing **K3 (BE)** removes `AD` (connected to `A` and `D`), which is unrelated to `B` or `E`. This indicates the rule may prioritize removing tracks that are not directly related to the inspection pair but disrupt connectivity.  

**Evidence**:  
- **Trajectory H05** shows **K3** removes `AD` (indirect path between `B` and `E`) and later adds `BE` (direct connection). This supports the hypothesis that **K3** targets tracks connected to `B` or `E` when the relationship is indirect.  

**Conclusion**:  
The skill relies on pre-press relationship classification to determine the button's effect. However, the exact track modified depends on the current state, requiring further observation to refine rules.
