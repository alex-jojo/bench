# Rail Junction rule tables

All twelve instances use five stations (A, B, C, D, E) and three buttons (K1, K2, K3). A state is the set of tracks currently present. Each track joins two distinct stations and can be used in either direction. Each instance uses the same rules across all of its histories and test cases.

## Information given to the agent

For the current instance, publish the station pair inspected by each button and the following branch definitions. Determine the branch from the track map immediately before the press.

- **Direct** means a track joins the inspected stations, including when another route also exists.
- **Indirect** means there is no direct track, but a path through one or more other stations connects them.
- **Disconnected** means no path connects them.

A press adds or removes a single specified track. Adding an existing track or removing an absent one leaves the map unchanged. All other tracks keep their previous state.

## Author answer key

Each pair column names the stations inspected by that button. The three edits in the next column correspond to **direct / indirect / disconnected**, in that order. For example, `+AE` adds the track between A and E, and `-CD` removes the track between C and D. Publish only the inspected pairs in the instance prompt. The edits are inferred from histories.

| Instance | K1 pair | K1 edits | K2 pair | K2 edits | K3 pair | K3 edits |
|---|---|---|---|---|---|---|
| R01 | `AB` | `-AB` / `-CD` / `+AE` | `CD` | `-AC` / `+AD` / `+BC` | `BE` | `-BE` / `-DE` / `+BE` |
| R02 | `BC` | `+DE` / `+BC` / `-AE` | `DE` | `-DE` / `-BD` / `+CE` | `AC` | `-AB` / `+AD` / `+AC` |
| R03 | `CD` | `-CE` / `-BD` / `+AC` | `AE` | `+BC` / `+AE` / `-DE` | `BD` | `-BD` / `-AD` / `+BE` |
| R04 | `DE` | `-DE` / `+BC` / `+AD` | `AB` | `-CE` / `-AE` / `+AB` | `CE` | `+BD` / `+CE` / `-AC` |
| R05 | `AE` | `+CD` / `-BE` / `+AE` | `BC` | `-BC` / `+AB` / `-DE` | `AD` | `-AC` / `+AD` / `+BD` |
| R06 | `AC` | `-AD` / `+BE` / `+AC` | `BE` | `+CE` / `-AE` / `+BD` | `CD` | `-CD` / `+CD` / `-AB` |
| R07 | `BD` | `+AE` / `-CD` / `+AB` | `AC` | `-AC` / `-BC` / `+DE` | `DE` | `-BD` / `+DE` / `+CE` |
| R08 | `CE` | `-CE` / `+BD` / `-AB` | `BD` | `+AD` / `-DE` / `+BC` | `AE` | `-BE` / `+AE` / `+CD` |
| R09 | `AD` | `-AE` / `-BC` / `+AD` | `CE` | `-CE` / `+BE` / `+AC` | `AB` | `+CD` / `+AB` / `-BD` |
| R10 | `BE` | `+AC` / `+BE` / `-CD` | `AD` | `-AD` / `-DE` / `+AB` | `BC` | `-CE` / `+BD` / `+BC` |
| R11 | `AC` | `-AC` / `+AE` / `-BD` | `BD` | `-CD` / `+BD` / `+DE` | `AE` | `+BC` / `-BE` / `+CE` |
| R12 | `DE` | `+AB` / `-CE` / `+BD` | `BC` | `-BC` / `-AC` / `+BC` | `AD` | `-DE` / `+AD` / `+AE` |
