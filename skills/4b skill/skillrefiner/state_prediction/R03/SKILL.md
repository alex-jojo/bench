---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (AB)
- **Direct**: Remove AB (confirmed in R03/H15, H19, H02)
- **Disconnected**: Add AB (R03/H09, H12, H02)
- **Indirect**: Remove BE (R03/H05, H06, H16)

### K2 (CD)
- **Disconnected**: Add CD (R03/H09, H12, H10)
- **Direct**: Remove CD (R03/H02, H12, H15)
- **Indirect**: Remove BD (R03/H06, H11, H20)

### K3 (BE)
- **Direct**: Remove BE (R03/H01, H15, H19)
- **Disconnected**: Add DE (R03/H07, H12, H17)
- **Indirect**: Add DE (R03/H18, H17, H19)

## Key Observations
- R03/H07: K3 (BE) disconnected → add DE (conflicts with BE rule)
- R03/H18: K3 (BE) indirect → add DE (unresolved case)
- R03/H06: K1 (AB) indirect → remove BE (unrelated to AB)
- R03/H16: K1 (AB) disconnected → remove BE (conflict with AB rule)

## Unresolved Cases
- K3 (BE) disconnected → add DE (not BE)
- K1 (AB) indirect → remove BE (not AB)
- K2 (CD) indirect → remove BD (not CD)

## Confirmed Rules
- K1: Direct → remove AB; Disconnected → add AB; Indirect → remove BE
- K2: Disconnected → add CD; Direct → remove CD; Indirect → remove BD
- K3: Direct → remove BE; Disconnected → add DE; Indirect → add DE