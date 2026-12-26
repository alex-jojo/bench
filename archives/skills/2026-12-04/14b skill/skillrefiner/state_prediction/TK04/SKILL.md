## Transition rules

Infer how the requested action changes the pre-action state by strictly applying valve-specific rules to connected tanks based on their comparison state (HIGH/EQUAL/LOW). Only tanks directly connected to the opened valve may change during its operation. Non-connected tanks retain their pre-action values.

**Valve-specific rules:**
- **V1 (A-B):**
  - LOW (A < B): B += 1
  - EQUAL: No change
  - HIGH (A > B): A -= 1
- **V2 (B-C):**
  - LOW (B < C): B += 1, C -= 1
  - EQUAL: B += 1, C += 1
  - HIGH (B > C): B -= 1, C += 1
- **V3 (C-D):**
  - LOW (C < D): C += 1
  - EQUAL: No change
  - HIGH (C > D): D += 1

All changes occur simultaneously. If a resulting level is below zero, set it to zero.