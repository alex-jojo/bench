---
name: r04-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Button-specific rules based on inspection pair relationship

#### K1 (AB)
- **Direct**: Remove AB (e.g., H01-3, H10-1, H19-3). Exception: Adds CE when AB is direct (H01-2, H08-2, H11-1).
- **Indirect**: Add AB (e.g., H01-1, H08-1, H10-7, H16-1). Exception: Removes AD when AB is disconnected (H09-4, H10-3, H14-4).
- **Disconnected**: Add AB (e.g., H01-1, H08-1, H10-7, H16-1). Exception: Removes AD when AB is disconnected (H09-4, H10-3, H14-4).

#### K2 (CD)
- **Direct**: Remove CD (e.g., H05-6, H08-5, H16-6). Exception: Removes AB instead of CD when CD is direct (H11-4).
- **Indirect**: Remove BD (e.g., H03-3, H10-2, H12-1). Exception: Removes other connected tracks (H11-4).
- **Disconnected**: Add CD (e.g., H05-5, H08-4, H14-2). Exception: Adds other tracks (H11-3).

#### K3 (BE)
- **Direct**: Remove BE (e.g., H01-3, H10-1, H19-3). Exception: Adds DE instead of BE when BE is disconnected (H04-2, H12-3, H19-6).
- **Indirect**: Add AC (e.g., H03-2, H16-4). Exception: Adds DE when BE is disconnected (H04-2, H12-3, H19-6).
- **Disconnected**: Add DE (e.g., H04-2, H12-3, H19-6). Exception: Adds AC when BE is indirectly connected (H03-2, H16-4).

### General rules
- The inspection pair determines the relationship (direct, indirect, disconnected) before the action.
- Edits target the inspection pair's track or connected tracks based on the relationship.
- Exceptions occur when non-inspection-pair tracks are modified (e.g., H01-2, H01-4, H11-1, H11-4).