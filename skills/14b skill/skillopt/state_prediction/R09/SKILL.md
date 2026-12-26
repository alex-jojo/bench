

## Rule: Button K1 (AB) Edit Logic
- If AB is **direct** (track present): remove AB
- If AB is **indirect** (connected via other stations): add AB
- If AB is **disconnected** (no path): add AB

## Rule: Button K2 (CD) Edit Logic
- If CD is **direct** (track present): remove CD
- If CD is **indirect** (connected via other stations): add BD
- If CD is **disconnected** (no path): add CD

## Rule: Button K3 (BE) Edit Logic
- If BE is **direct** (track present): remove BE
- If BE is **indirect** (connected via other stations): add BE
- If BE is **disconnected** (no path): add BE

## Rule: State Transition Constraints
- Edits depend on the pre-press relationship of the inspection pair (direct/indirect/disconnected), not the target track's presence.
- All edits require checking the inspection pair's connectivity state before applying the rule.
