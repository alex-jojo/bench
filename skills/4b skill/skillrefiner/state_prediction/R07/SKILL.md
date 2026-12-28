---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (AB)
- **Direct**: Add indirect track CE (e.g., R07/H11, H12, H14)
- **Disconnected**: Add indirect track AC (e.g., R07/H03, H05, H06)
- **Indirect**: Remove track AB (e.g., R07/H06, H12, H14)

### K2 (CD)
- **Direct**: Remove track CD (e.g., R07/H04, H10, H14)
- **Disconnected**: Add track BE (e.g., R07/H03, H10, H18)
- **Indirect**: Add track CD (e.g., R07/H09, H15)

### K3 (BE)
- **Direct**: Remove track BE (e.g., R07/H04, H07, H14)
- **Disconnected**: Add indirect track DE (e.g., R07/H02, H07, H18)
- **Indirect**: Add direct track BE (e.g., R07/H01, H19, H20)

### Notes
- K1 adds CE when AB is direct (R07/H11), but adds AC when AB is disconnected (R07/H03)
- K2 adds BE when CD is disconnected (R07/H10), but adds CD when CD is indirect (R07/H09)
- K3 adds DE when BE is disconnected (R07/H02), but adds BE when BE is indirect (R07/H19)
- Conflicts in R07/H18 (K2 adds BE when CD is disconnected) and R07/H15 (K1 adds AC when AB is disconnected) suggest contextual state affects outcomes

## Key Observations
- R07/H18: K2 adds BE when CD is disconnected (conflicts with expected CD track)
- R07/H15: K1 adds AC when AB is disconnected (conflicts with expected AB track)
- R07/H07: K3 adds DE when BE is disconnected (expected BE track)
- R07/H19: K3 adds BE when BE is indirect (expected direct track)

