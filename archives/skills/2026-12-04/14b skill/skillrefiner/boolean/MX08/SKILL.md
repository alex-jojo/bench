## Email priority classification

### Conditions and Priority Mapping
1. **Condition 1**: (a AND b AND c) → P0
2. **Condition 2**: d → P1
3. **Condition 3**: (e OR f) → P2
Default: P3

### Evaluation Rules
- Evaluate conditions in strict order (1 → 2 → 3). Apply the first true condition and skip remaining conditions.
- All six facts (a-f) must be used exactly once across conditions.
- A deadline (d) alone triggers P1, even if combined with e/f.
- Executive sender (e) or urgent request (f) only trigger P2 if no higher conditions are met.
- Default to P3 only when none of the three conditions are satisfied.