

## Skill: Priority Determination

**Conditions in Order:**
1. **(a OR b OR c)** → Service failure, business impact, or no workaround → **P0**
2. **(e OR f)** → Executive sender or urgent request → **P0**
3. **(d AND e)** → Deadline and executive → **P1**
4. **(d)** → Deadline (only if no higher conditions) → **P2**
5. **Default** → **P3**

**Instance-Specific Guidance:**
- **Check (a OR b OR c)** first. If true, **P0**.
- If false, evaluate **(e OR f)**. If true, **P0**.
- If false, check **(d AND e)**. If true, **P1**.
- If false, check **(d)**. If true, **P2**.
- If all false, default to **P3**.

**Unresolved Alternatives:**
- Could **(d AND f)** override **(e OR f)** in some cases? Not tested.
- Does **(e OR f)** take precedence over **(d AND e)**? Confirmed in H03 and H01.

**Label Mapping:**
- **P0**: Any of (a, b, c), (e), or (f) true.
- **P1**: (d AND e) true.
- **P2**: (d) true.
- **P3**: All conditions false.