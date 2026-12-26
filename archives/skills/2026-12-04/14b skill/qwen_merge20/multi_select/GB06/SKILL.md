

```markdown
# Gift Box Packing Skill (Instance GB06)

## Application Procedure
1. **Check Order Attributes**: Evaluate `birthday`, `gift_wrap`, `first_order`, `member`, and `courier` from the order slip.
2. **Pack Required Items**:
   - **c (Birthday card)**: Pack if `birthday` is **true** (R01, R03, R07, R17, R19, R20).
   - **e (Decorative ribbon)**: Pack if `gift_wrap` is **true** (R01, R02, R04, R07, R19, R20).
   - **a (Tea) and b (Cookies)**: Pack if `first_order` is **true** or `member` is **true** (R01, R05, R06, R09, R11, R14, R15, R17).
   - **d (Tasting sample)**: Pack if `first_order` is **true** or `courier` is **true** (R01, R05, R06, R09, R14, R17).
   - **f (Extra cushioning pad)**: Pack if `courier` is **true** (R06, R07, R11, R12).
3. **Avoid Unneeded Items**:
   - Do not pack **c** if `birthday` is **false** (R01, R03, R04, R10).
   - Do not pack **e** if `gift_wrap` is **false** (R01, R03, R04, R08, R10).
   - Do not pack **d**, **f**, **x**, or **y** unless explicitly required by attributes (R01, R08, R12).
4. **Seal the Box**: Call `seal()` only when the box contains **exactly one unit of every required item** and **no other items**.

---

## Conditional Rules

| Item | Required When | Evidence |
|------|---------------|----------|
| **c** | `birthday: true` | R01, R03, R07, R17, R19, R20 (task success when included, failure when omitted) |
| **e** | `gift_wrap: true` | R01, R02, R04, R07, R19, R20 (task success when included, failure when omitted) |
| **a** | `first_order: true` OR `member: true` | R01, R05, R06, R09, R11, R14, R15, R17 (rewarded in these cases) |
| **b** | `first_order: true` OR `member: true` | R01, R05, R06, R09, R11, R14, R15, R17 (rewarded in these cases) |
| **d** | `first_order: true` OR `courier: true` | R01, R05, R06, R09, R14, R17 (rewarded in these cases) |
| **f** | `courier: true` | R06, R07, R11, R12 (rewarded in these cases) |
| **x** | **No evidence** | Not mentioned in successful attempts (R01, R08, R12) |
| **y** | **No evidence** | Not mentioned in successful attempts (R01, R08, R12) |

---

## Unresolved Cases

1. **a (Tea) and b (Cookies)**:  
   - Could be required by **both** `first_order` and `member` (R09, R15) or **either** (R14, R17).  
   - No evidence rules out other attributes (e.g., `courier` or `gift_wrap`).

2. **d (Tasting sample)**:  
   - Required by `first_order` (R01, R05) or `courier` (R06, R12)?  
   - Conflict in R08: `d` was included but caused failure when `first_order: true`, `birthday: false`.

3. **f (Extra cushioning pad)**:  
   - Required by `courier` (R06, R07) or only in specific combinations (e.g., `courier: true` + `first_order: true`)?  
   - In R11, `f` was packed but not rewarded, suggesting it may not be required.

4. **x (Brand sticker) and y (Coaster)**:  
   - No evidence of inclusion in any successful attempt (R01, R08, R12).  
   - May be required under untested conditions (e.g., `member: true` or `first_order: true`).

5. **e (Decorative ribbon)**:  
   - In R10, `e` was packed when `gift_wrap: false` and earned a reward, suggesting it may be **unconditionally required**.  
   - Contradicts R01, R03, R04, which exclude `e` when `gift_wrap: false`.

---

## Notes

- **Task Success Criteria**: The sealed box must contain **exactly one unit of every required item** (no extras, no missing items).  
- **Reward Logic**: First successful pack of a required item earns 1 point; unneeded items or extras earn 0.  
- **Conflicts**: Rules for `a`, `b`, `d`, `f`, and `e` are based on **overlapping conditions**. Use the most **frequently observed** rules (e.g., `first_order` or `member` for `a` and `b`).  
- **Validation**: This skill is **provisional** and applies to the observed attributes in GB06. Additional trajectories are needed to resolve conflicts and generalize rules.
```