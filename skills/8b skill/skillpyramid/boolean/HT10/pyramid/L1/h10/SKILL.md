---
name: HT-ht10-h10
description: |
  Skill Induction for H10 with condition-a priority reuse
---

## Skill Induction for H10

**Observations:**
- **Condition a (meeting starts at 08:30):** True (08:30 < 09:00).
- **Condition b (intercity leg via train):** True (high-speed train).
- **Condition c (3 consecutive nights):** True.
- **Condition d (arrival at 23:00):** True (after 22:00 cutoff).
- **Condition e (first visit):** True.
- **Condition f (at least two people):** True.

[reuse skill: condition-a-priority-rules | when: condition a is true | provides: priority-based hotel selection]
