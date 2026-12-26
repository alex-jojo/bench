---
name: state-prediction-q06-h04
description: |
  Skill: Key Press Rearrangement Rules for Q06
---

### Skill: Key Press Rearrangement Rules for Q06

**Supported Rules:**
1. **K1 (Green)**:
   - **BOTH_LEFT**: Swap the two green cards to positions 2 and 6 (observed in step H04-2).
   - **BOTH_RIGHT**: Rotate the first three positions left by one (observed in steps H04-6 and H04-7).

2. **K3 (Red)**:
   - **BOTH_LEFT**: Move the first red card to position 5 (observed in step H04-5).

**Unresolved Cases:**
- **K1 (SPLIT)**: No consistent pattern observed (e.g., step H04-3 shows no change to green cards but alters other positions).
- **K2 (SPLIT)**: Inconsistent behavior (e.g., step H04-1 moves blue cards, but step H04-4 leaves them unchanged).

**Evidence:**
- Trajectory H04 confirms K1’s **BOTH_LEFT** and **BOTH_RIGHT** rules.
- Trajectory H04-5 supports K3’s **BOTH_LEFT** rule.
- K2’s behavior remains ambiguous due to conflicting outcomes in SPLIT cases.
