---
name: r11-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Button-specific edits based on inspection pair relationship

**K1 (AB)**
- **direct**: Remove AB (H01-3, H07-2, H09-4, H16-2)
- **indirect**: Add BE (H09-5, H16-3)
- **disconnected**: Add BE (H01-6, H09-5, H10-6)
  > Unresolved: Inconsistent edits in H01-4 and H07-4 (removed BD/CD instead of BE)

**K2 (CD)**
- **direct**: Remove a D-connected track (AD in H01-1, H07-5, H10-1; CD in H18-2)
- **indirect**: Add CD (H12-2, H19-5)
- **disconnected**: Add DE (H12-1, H19-3)
  > Unresolved: Conflicting direct edits (AD vs CD) in H18-2 and H19-1

**K3 (BE)**
- **direct**: Add AC (H01-7, H16-4)
- **indirect**: Remove CE (H09-1, H18-1)
- **disconnected**: Add AE (H01-2, H12-3)
  > Unresolved: In H01-4, K3 removed BD instead of adding BE when AB was disconnected

## Key observations
- K1's disconnected action consistently adds BE in 4/5 cases (H01-6, H09-5, H10-6, H16-3), but H01-4 and H07-4 deviate.
- K2's direct action removes AD in 3/4 cases (H01-1, H07-5, H10-1) but removes CD in H18-2.
- K3's indirect action removes CE in 2/5 cases (H09-1, H18-1), but H13-1 shows no effect when BE was disconnected.
- All buttons maintain other tracks unchanged unless explicitly modified by the action.
