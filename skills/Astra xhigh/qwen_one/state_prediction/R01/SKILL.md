# R01 — Update an undirected track map

On the original map, check the pressed key's assigned pair. If its track is present, use **direct**, even when another route exists. Otherwise trace tracks from one endpoint: reaching the other by any path gives **indirect**; exhausting the reachable stations gives **disconnected**.

| Key and inspected pair | Direct | Indirect | Disconnected |
|---|---|---|---|
| K1, AB | Remove AB | Remove CD | Add AE |
| K2, CD | Remove AC | Add AD | Add BC |
| K3, BE | Remove BE | Remove DE | Add BE |

Apply exactly one edit to a copy of the full track set. An addition leaves an existing track present. A removal leaves an absent track absent. Preserve every other track, and list each undirected track once.

- **K1.** H08 step 1 removed AB with both AB and the alternative A–D–B route present. H02 step 3 started with {AD, BC, CD}: A reached B via D and C, so CD disappeared. The next K1 press found A and B disconnected and added AE.
- **K2.** H03 step 1 removed AC while the inspected track CD remained present. H04 step 1 found C isolated and added BC. In step 3, C now reached D via B, and K2 added AD.
- **K3.** H01 step 1 removed BE with the direct track present. H04 step 2 removed DE when B reached E via D. H04 step 5 found E isolated and added BE.

Each of the nine cases has a visible one-track change. H02 and H04 missed their terminal goals, but each intermediate track map still records the actual edit.
