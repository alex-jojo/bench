

# Combined Skill for Promotion Selection

## **Ordered Conditions and Promotions**
1. **If (e AND f) is true** → **Free shipping**  
   - *Supported by*: H02, H14  
   - *Conflict note*: H04 rules out "CNY 20 off" when e and f are true (but this condition is separate).

2. **If (d AND e) is true** → **CNY 20 off**  
   - *Supported by*: H11, H13, H16  
   - *Conflict note*: H14 suggests "Double points" might apply if a, c, d are true, but this overlaps with d and e in condition 2 (violates task's unique fact usage rule).

3. **If (a AND b AND d) is true** → **CNY 20 off**  
   - *Supported by*: H16  
   - *Conflict note*: H12 claims "Double points" applies when a AND b are true (but d is false in that case).

---

## **Default**
- **If all three conditions are false** → **No promotion**

---

## **Unresolved Conflicts**
- **Condition 2 vs. Condition 3**: Both use `d` (subtotal ≥ CNY 200) and `e` (store-brand item), violating the task's requirement that each fact is used once across conditions.  
- **Double points ambiguity**: H12 and H14 imply "Double points" might be tied to `a AND b` or `a AND c AND d`, but no clear mapping exists due to overlapping facts.

---

## **Instance-Specific Guidance**
1. **Prioritize (e AND f)** first for **Free shipping**.  
2. If false, check **(d AND e)** for **CNY 20 off**.  
3. If false, check **(a AND b AND d)** for **CNY 20 off**.  
4. If all three fail, default to **No promotion**.  

**Note**: Conflicts in condition mappings (e.g., overlapping `d` and `e`) suggest the actual rules may require re-evaluation. Avoid assuming "Double points" applies unless `a`, `b`, and `c` are explicitly confirmed (H12, H14).