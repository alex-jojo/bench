## Skill: Predict one track edit

Treat the `before` map as a set of undirected tracks (`AB` = `BA`). Look up the button’s pair in `inspection_pairs` and classify it **before** applying the edit: **direct** if the pair’s track exists (even if another route exists), **indirect** if only a multi-track route exists, and **disconnected** if no route exists.

- **K1 inspects AB:** direct → remove `AB` (H01 step 3, even with A–D–B available); indirect → remove `CD` (H18 step 4, A–E–B); disconnected → add `AE` (H18 step 3, A isolated).
- **K2 inspects CD:** direct → remove `AC` (H02 step 2, even with C–A–D available); indirect → add `AD` (H13 step 6, C–B–D); disconnected → add `BC` (H13 step 5, C and D in separate components). In H13, adding `BC` changes the classification for the next K2 press.
- **K3 inspects BE:** direct → remove `BE`; indirect → remove `DE`; disconnected → add `BE`. H16 shows all three: step 1 removes `BE` despite the B–D–E route, step 2 removes `DE` once that route is the only connection, and step 4 adds `BE` when E is isolated.

Apply only the selected edit and return the complete resulting track set. Adding a present track or removing an absent one leaves the map unchanged; such an observation alone does not identify the edit. Learn from each before/after comparison regardless of terminal reward: H02, H16, and H18 failed to reach their goals, but their transitions still support the rules. All nine button–relationship cases are resolved by observed changes.