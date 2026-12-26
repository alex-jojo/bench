---
name: CO-co01-h10
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation**:  
For the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`, the correct label was `@example/core`. This implies that **none of the three conditions** evaluated to `true`, and the **default** was applied.  

**Established Rules**:  
1. **Condition 1**: If `(a AND f)` is true → label `@example/payments`.  
   - `a` is false (not in `payments`), `f` is true (ends with `.py`).  
   - Condition 1 is **false**.  
2. **Condition 2**: If `(b AND c)` is true → label `@example/quality`.  
   - `b` is false (not in `tests`), `c` is true (`generated` directory).  
   - Condition 2 is **false**.  
3. **Condition 3**: If `(d OR e)` is true → label `@example/sdk-tooling`.  
   - `d` (v2) and `e` (models) are both false.  
   - Condition 3 is **false**.  

**Default Applied**:  
Since all three conditions are false, the **default** label `@example/core` is used.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is inferred from this single example. Other possibilities (e.g., different combinations of facts in conditions) remain untested.  
- For instance, if a path has `a` and `f` (e.g., `sdk/src/payments/file.py`), it would trigger Condition 1. However, this has not been observed in the provided trajectory.  

**Instance-Specific Guidance**:  
- **Prioritize** checking `a` (payments module) and `f` (`.py` file) for Condition 1.  
- **Check** `b` (test file) and `c` (generated) for Condition 2.  
- **Check** `d` (v2) or `e` (models) for Condition 3.  
- If all three are false, default to `@example/core`.  

**Supporting Trajectory**:  
- **H10** confirms that the default applies when `a`, `b`, `d`, and `e` are false, and `c` and `f` are true.
