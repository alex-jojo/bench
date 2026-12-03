q12-next-state

## Transition rules

When pressing a key, first verify color distribution (BOTH_LEFT/BOTH_RIGHT/SPLIT). For same-half cases (BOTH_LEFT/BOTH_RIGHT), press the key to move both cards toward the front (positions 1-3 for BOTH_LEFT, positions 4-6 for BOTH_RIGHT) **only if** they are not already in target positions. For K2 (Green) in SPLIT cases, move the right green card leftward **only if** it's not already in the left half. Avoid pressing keys when cards are already in correct positions. Do not press keys in BOTH_RIGHT cases due to risk of counterproductive swaps.