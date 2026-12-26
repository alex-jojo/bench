

**Relationship Classification**
- **Direct**: Track exists between the inspection pair.
- **Disconnected**: No track or path connects the pair.
- **Indirect**: Connected via other stations (not observed in success patterns).

**State Transition Constraints**
- Direct relationships trigger edits to the inspection pair's track (e.g., remove BE for K3).
- Indirect relationships trigger removal of non-inspection tracks (e.g., remove BD for K2).
- Disconnected relationships trigger addition of the inspection pair's track (e.g., add BE for K3).

**K1 (AB) Rules**
- If AB is **direct**, remove AB.
- If AB is **disconnected** or **indirect**, add AB.

**K2 (CD) Rules**
- If CD is **direct**, remove CD.
- If CD is **disconnected** or **indirect**, add CD.
