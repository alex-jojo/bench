---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (AB)
- **Disconnected**: Add AB (e.g., R09/H08, H17)
- **Direct**: Add DE (e.g., R09/H19, H20)

### K2 (CD)
- **Direct**: Remove CD (e.g., R09/H03, H14)
- **Disconnected**: Add BD (e.g., R09/H04, H14)

### K3 (BE)
- **Disconnected**: Add BE (e.g., R09/H06, H12, H14)
- **Direct**: Remove BE (e.g., R09/H14, H17)
- **Indirect**: Remove track connected to B or E (e.g., AD, R09/H06, H12)

## Key observations
- **R09/H06**: K3 (BE) with indirect relationship removes BE (not connected to any track), conflicting with rule. Resolved by prioritizing inspection pair BE over non-inspection tracks.
- **R09/H12**: K3 (BE) with indirect relationship removes AD (connected to B), aligning with rule.
- **R09/H19**: K1 (AB) with direct relationship adds DE (unrelated to AB), indicating rule may target non-inspection tracks.

## Conflicts
- **K3 indirect rule**: Conflicting observations (R09/H06 vs. H12) resolved by prioritizing BE as the target track when present.
