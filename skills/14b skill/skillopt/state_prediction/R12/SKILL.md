

**Rail Junction Edit Rules**

- **K1 (AB)**
  - **Direct**: Remove AB
  - **Indirect**: Add AB
  - **Disconnected**: Add AE [H15/H04] / Add AB [success]

- **K2 (CD)**
  - **Direct**: Remove CD
  - **Indirect**: Add CD
  - **Disconnected**: Add CD

- **K3 (BE)**
  - **Direct**: Add AD [success] / Remove BD [failure]
  - **Indirect**: Add AD
  - **Disconnected**: Add BD

**State Transition Constraints**
- Tracks are undirected (AB = BA)
- Relationship classification requires checking both direct tracks and indirect connectivity
- Edits must not create duplicate tracks (e.g., AB and BA are equivalent)
- For K3, disconnected BE triggers BD addition regardless of other connections

**Conflict Notes**
- K1's disconnected case shows conflicting evidence: AE addition (H15/H04) vs AB addition (success)
- K3's direct case has conflicting actions: AD addition (success) vs BD removal (failure)
- Relationship classification depends on inspection pair state, not button's own track
