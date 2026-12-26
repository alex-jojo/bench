## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

**Key Rules:**
1. When pressing a key, first verify the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of its assigned color cards in the current state. This must be re-confirmed explicitly for each action (Cluster 100).
2. For K1 (B):
   - If both B cards are in BOTH_LEFT, swap positions 1 and 3 (observed in H02 step 3, H12 K1 BOTH_LEFT).
   - If B cards are SPLIT, swap their positions and exchange adjacent non-B cards in the same half (Cluster 1).
3. For K2 (R):
   - If both R cards are in BOTH_LEFT, swap positions 1 and 5 (Cluster 2).
   - If R cards are in BOTH_RIGHT, shift them left by one position (Cluster 2).
4. For K3 (G):
   - If both G cards are in BOTH_RIGHT, swap leftmost G with card immediately to its left (pos4↔pos5, pos5↔pos6) (Cluster 2).
   - If G cards are in BOTH_LEFT, move rightmost G to position 6 (Cluster 2).
5. **Guardrail:** Apply rules only after at least two distinct, non-overlapping observations of the same key-color-configuration (e.g., K1+B+SPLIT) exist in the training data (Cluster 101).