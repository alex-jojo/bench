## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

**Key Rules:**
1. **K1 (R):** When red cards are SPLIT, rotate the left half [1-3] right (1→2→3→1). If reds are BOTH_LEFT, no action. If BOTH_RIGHT, swap positions 4↔5 (confirmed in H17).
2. **K2 (G):** When greens are SPLIT, swap positions 4↔6 (H01, H04). If greens are BOTH_RIGHT, rotate queue left by 1 (H04). If BOTH_LEFT, no action.
3. **K3 (B):** When blues are SPLIT, swap 2↔3 and 5↔6 (H04). If blues are BOTH_LEFT, swap 1↔4 (H01). If BOTH_RIGHT, swap 3↔6 (H17).

**Guardrails:**
- Only cards of the inspected color (K1: R, K2: G, K3: B) may be affected. No cross-color interactions (Cluster 103).
- Apply rules only after observing at least two distinct states for the same key/color-configuration (Cluster 101, 102).