

## Key-Specific Rearrangement Rules

### K1 (G)
- **BOTH_LEFT**: Use source order [1,2,4,5,6,3] (H10 step 1). Example: Swap positions 3 and 6.
- **SPLIT**: Use source order [5,1,2,3,4,6] (H12, H20 steps). Example: G cards at 2/4 → 1/2.
- **BOTH_RIGHT**: Use source order [4,5,1,2,3,6] (H10 step 1). Example: G cards at 5/6 → 1/5.

### K2 (R)
- **BOTH_LEFT**: Use source order [4,1,2,3,5,6] (H04, H17 steps). Example: Swap positions 1-2 and 3-4.
- **SPLIT**: Use source order [1,2,5,4,3,6] (H20 step 3). Example: R cards at 3/5 → 2/4.
- **BOTH_RIGHT**: Use source order [1,2,5,4,3,6] (H04 step 1). Example: Swap positions 4 and 6.

### K3 (B)
- **BOTH_LEFT**: Use source order [1,3,2,4,5,6] (inferred from partial data).
- **SPLIT**: Use source order [6,1,2,3,4,5] (H18 step 1). Example: B cards at 1/4 → 1/3.
- **BOTH_RIGHT**: Use source order [3,1,2,4,5,6] (H14 step 1). Example: Swap positions 1 and 3.
