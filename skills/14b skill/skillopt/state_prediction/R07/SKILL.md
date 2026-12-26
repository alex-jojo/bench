

## Resolved Contradictions

- K1 (AB) retains failure group rules for consistency with H05 corrections
- K2 (CD) adopts success group's simplified rule (ignoring failure group's indirect case due to lack of supporting evidence)
- K3 (BE) adopts success group's rule to resolve contradictions between H06 and H07

## Relationship Determination

To classify a pair (X,Y):
1. Check if XY track exists (direct)
2. If not, check if X and Y are connected via other stations (indirect)
3. If neither, classify as disconnected

Example: In H15 step 1 (CD pair), CD track doesn't exist but C-D are connected via B (BC and BD), so relationship is indirect.

## Button Edit Rules

### K1 (AB)
- If AB is direct: remove AB
- If AB is indirect: add AE
- If AB is disconnected: add AC

### K2 (CD)
- If CD is direct: remove CD
- If CD is disconnected: add CD

### K3 (BE)
- If BE is direct: remove BE
- If BE is indirect: add BE
- If BE is disconnected: add DE

## State Transition Rules

When pressing a button:
1. Determine the inspection pair's relationship (direct/indirect/disconnected)
2. Apply the corresponding edit from the button's rule table
3. Preserve all tracks not involved in the edit

Example: Pressing K2 when CD is indirect (H15 step 1) removes AD, leaving BC, BD unchanged.
