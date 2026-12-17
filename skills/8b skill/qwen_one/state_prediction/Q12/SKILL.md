

```markdown
# Rearrangement Skill for Q12

## Supported Rules
- **K1 (Blue)**:
  - **BOTH_LEFT**: Swap the two blue cards within the first half.
  - **SPLIT**: Move the left blue card to the left half and the right blue card to the right half.
  - **BOTH_RIGHT**: Move the right blue card to the left half.

- **K2 (Green)**:
  - **SPLIT**: Move the first green card (in the first half) to the end of the queue.
  - **BOTH_LEFT**: Swap the two green cards within the first half.
  - **BOTH_RIGHT**: Move the second green card to the start of the queue.

- **K3 (Red)**:
  - **SPLIT**: Move the second red card (in the second half) to the left half.
  - **BOTH_LEFT**: Swap the two red cards within the first half.
  - **BOTH_RIGHT**: Move the first red card to the left half.

## Applicability
- **K1** and **K2** use **BOTH_LEFT** and **SPLIT** cases in multiple trajectories (e.g., H05 for K3, H02 for K2).
- **K3** shows consistent behavior in **SPLIT** (H01) and **BOTH_LEFT** (H05) cases.

## Unresolved Cases
- **K1** in **BOTH_RIGHT** and **K2** in **BOTH_RIGHT** require further verification.
- **K3** in **BOTH_RIGHT** is not explicitly tested in provided trajectories.

## Evidence
- **H05** (K3 in BOTH_LEFT): Red cards swapped positions in first half.
- **H02** (K2 in SPLIT): First green card moved to end.
- **H01** (K3 in SPLIT): Second red card moved to left half.
```