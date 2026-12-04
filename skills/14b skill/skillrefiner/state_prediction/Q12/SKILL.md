## Transition rules

For each key press, first identify the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards. Apply the following deterministic rules:

- **K1 (B)**
  - **BOTH_LEFT**: Swap positions 2 and 4 (Cluster 0)
  - **SPLIT**: Swap left B card with first G in right half (Cluster 2)
  - **BOTH_RIGHT**: [Unresolved - defer until validated] (Cluster 102)

- **K2 (G)**
  - **BOTH_LEFT**: Flip left/right halves (Cluster 0)
  - **BOTH_RIGHT**: Move first G to front (Cluster 1)
  - **SPLIT**: Swap positions 3 and 6 (Cluster 1)

- **K3 (R)**
  - **BOTH_LEFT**: Swap R cards in left half and move third card to end (Cluster 2)
  - **SPLIT**: Swap right R with preceding card (Cluster 1)
  - **BOTH_RIGHT**: Swap positions 1-6 (Cluster 0)

When a configuration lacks explicit rules (e.g., K1/BOTH_RIGHT), defer action until sufficient traces validate the behavior (Cluster 102).