---
name: r12-next-state
description: Predict the complete state after one action.
---
## Transition rules
### K1 (AB inspection pair)
- **AB is direct**: Remove AB (supported by H05 step 2, H12 step 6, H19 step 3). Anomalies: H02 step 3 removes BE instead (unresolved).
- **AB is indirect**: Add AB (supported by H07 step 7, H12 step 6, H19 step 1). Anomalies: H16 step 5 removes AE when AB is direct (unrelated to AB's state).
- **AB is disconnected**: Add a track connecting A to a station linked to B (e.g., AE if BE exists, AD if DE exists). Supported by H01 step 2, H03 step 2, H12 step 2.

### K2 (CD inspection pair)
- **CD is direct**: Remove CD (supported by H03 step 1, H08 step 1, H12 step 1, H19 step 8).
- **CD is disconnected**: Add CD (supported by H01 step 1, H03 step 4, H16 step 3, H20 step 2).
- **CD is indirect**: Remove a single path track between C and D (e.g., AC, CE). Supported by H05 step 4, H07 step 3, H12 step 3. Anomalies: H05 step 4 removes multiple tracks (AC and CE) as an outlier.

### K3 (BE inspection pair)
- **BE is direct**: Add AD (supported by H05 step 1, H14 step 1, H17 step 4). Contradictions: H06 step 5 removes AD when BE is direct (unresolved).
- **BE is indirect**: Remove CE (supported by H05 step 3, H10 step 4, H19 step 7). Contradictions: H14 step 8 removes BD when BE is indirect (unrelated to CE).
- **BE is disconnected**: Add BD (supported by H05 step 5, H10 step 3, H19 step 5). Contradictions: H06 step 2 adds AD when BE is direct (conflict with H06 step 5).

### Unresolved Conflicts
- K1: Inconsistent target tracks when AB is direct (e.g., BE vs. AB). Supported by H02 step 3 (removes BE) vs. H05 step 2 (removes BE) vs. H19 step 3 (removes BE).
- K3: No consistent rule for BE direct → AD (H05 step 1) vs. BE direct → remove AD (H06 step 5).