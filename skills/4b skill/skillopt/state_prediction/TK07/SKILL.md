

Valve V1 Rules
- HIGH (A > B): [0, -1, 1, 0]
- EQUAL (A == B): [-1, 0, 0, 1]
- LOW (A < B): [0, 1, 0, 0]

Valve V2 Rules
- HIGH (B > C): [-1, 0, -1, 0]
- EQUAL (B == C): [0, 0, 0, 0]
- LOW (B < C): [-1, 1, -1, 0]

Valve V3 Rules
- HIGH (C > D): [1, -1, 1, 0]
- EQUAL (C == D): [0, 1, 1, 0]
- LOW (C < D): [0, -1, 0, 0]

Ordered decisions: [valve1, valve2, valve3] must be opened exactly once each in sequence. Repeating any valve invalidates the sequence.
