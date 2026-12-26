---
name: state-prediction-r06-h19
description: |
  Provisional Skill with K3 BE Relationship Delegation
---

### Provisional Skill

**Observations from trajectory H19:**

- **K1 (AB):**
  - When **AB is disconnected** (e.g., step 5), pressing **K1 adds AB** (direct connection).
  - When **BC is present** (step 8), pressing **K1 removes BC** (indirect effect not tied to AB).

- **K2 (CD):**
  - When **CD is disconnected** (step 1), pressing **K2 adds DE** (connects D to E, indirectly linking C and D via E).
  - When **CD is indirectly connected** (step 2), pressing **K2 removes AC** (removes a track connected to C).
  - When **BC is disconnected** (step 7), pressing **K2 adds BC** (connects B to C, indirectly linking C to D via B).

- **K3 (BE):**
  - [reuse skill: k3-be-relationship-edit | when: pressing K3 with BE inspection pair | provides: modify BE track based on B-E relationship state]

**Supported Rules:**
1. **If the inspection pair is disconnected**, the button **adds their direct track** (e.g., K1 adds AB, K3 adds BE).
2. **If the inspection pair is indirectly connected**, the button **removes a track connected to one of the pair** (e.g., K2 removes AC, K3 removes AE).
3. **If the inspection pair is directly connected**, the button **removes a track connected to one of the pair** (e.g., K1 removes BC).

**Unresolved Cases:**
- **K2 (CD)** in step 1 adds **DE** instead of **CD**, suggesting the rule may prioritize indirect connections over direct ones when the pair is disconnected.
- **K1 (AB)** in step 8 removes **BC** (not AB), indicating that the effect can target unrelated tracks when the pair is directly connected.

**Conclusion:**
Pressing a button toggles the presence of tracks connected to the inspection pair's stations, with the exact track chosen based on the pair's pre-press relationship. Direct connections add the inspection pair's track; indirect or disconnected pairs may remove or add tracks linked to one station. This skill applies to trajectory H19 and similar states.
