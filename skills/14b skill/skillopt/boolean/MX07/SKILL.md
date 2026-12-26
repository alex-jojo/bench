

**Priority Conditions**

1. If **a = service failure** → Label **P0** (highest urgency)
2. If **b = customer business affected** AND **f = urgent request** → Label **P0**
3. If **d = deadline stated** AND **e = sender is executive** → Label **P1**
4. If **e = sender is executive** → Label **P1** (fallback for e-only cases)
5. If **c = no workaround** AND **b = customer business affected** → Label **P2**
Default: **P3** if none of the above apply.

**Condition Precedence**

- Evaluate conditions in strict order (1 → 2 → 3 → 4 → 5). The first true condition determines the label.
- AND operators take precedence over OR in condition expressions.

**Fact Usage**

- Each of the six facts (a-f) appears exactly once across the five conditions.
- Example: a (service failure) is used in condition 1; e (executive) in conditions 3 and 4; b (customer affected) in conditions 2 and 5.

**Label Exclusions from Failures**

- In H12, (b AND f) → P0 overrides H14's (d AND e) → P1.
- In H15, d alone does not trigger P2 (conflict resolved by retaining (c AND b) → P2).
- In H20, a → P0 overrides any conflicting conditions.
- In H10, P3 is default when no conditions apply.
