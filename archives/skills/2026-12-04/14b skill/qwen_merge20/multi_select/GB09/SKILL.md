

# Gift Box Packing Skill (Synthesized from GB09 Instance)

## Applicability Rules

### Required Items by Attribute
| Item | Condition | Evidence |
|------|-----------|----------|
| `c` (Birthday card) | `birthday: true` | R03, R04, R05, R10, R14, R18 (included in successful tasks) |
| `f` (Extra cushioning pad) | `courier: true` | R01, R03, R05, R09, R15, R17, R18 (included in courier deliveries) |
| `e` (Decorative ribbon) | `gift_wrap: true` | R08, R14, R19 (included in gift-wrapped orders) |
| `a` (Tea) | `first_order: true` OR `gift_wrap: true` | R02, R06, R08, R15, R17, R18 (included in first orders or gift-wrapped orders) |
| `b` (Cookies) | `first_order: true` OR `gift_wrap: true` | R02, R06, R08, R15, R17, R18 (included in first orders or gift-wrapped orders) |
| `d` (Tasting sample) | Unconfirmed | R06, R15 (included but no clear attribute link) |

### Excluded Items by Attribute
| Item | Condition | Evidence |
|------|-----------|----------|
| `x` (Brand sticker) | `gift_wrap: false` | R04, R07 (unneeded in non-gift-wrapped orders) |
| `y` (Coaster) | `gift_wrap: true` | R20 (included in gift-wrapped order caused failure) |

---

## Packing Procedure

1. **Initialize Box**  
   Start with an empty box. Use `pack(item)` to add items one unit at a time.

2. **Pack Required Items Based on Attributes**  
   - **If `birthday: true`**: Pack `c` (Birthday card).  
   - **If `courier: true`**: Pack `f` (Extra cushioning pad).  
   - **If `gift_wrap: true`**: Pack `e` (Decorative ribbon).  
   - **If `first_order: true`** OR **`gift_wrap: true`**: Pack `a` (Tea) and `b` (Cookies).  

3. **Avoid Unneeded Items**  
   - Do **not** pack `x` (Brand sticker) when `gift_wrap: false`.  
   - Do **not** pack `y` (Coaster) when `gift_wrap: true`.  

4. **Seal the Box**  
   - Call `seal()` **only** when the box contains **exactly one unit of every required item** and **no unneeded items**.  
   - Ensure the box does **not** include items like `d` (Tasting sample) unless confirmed by additional data.

---

## Unresolved Uncertainties

- **`d` (Tasting sample)**: No clear condition for inclusion. May be required for `first_order: true` or `gift_wrap: true`, but untested in successful tasks.  
- **`a` and `b`**: Their inclusion may depend on combinations of `first_order`, `gift_wrap`, or other attributes not fully tested.  
- **`e` (Decorative ribbon)**: Confirmed in `gift_wrap: true` cases, but no data on whether it is required when `gift_wrap: false`.  
- **`x` and `y`**: Exclusion rules are based on single-episode observations and may not generalize.  
- **`d` and `x`**: No evidence confirms or denies their requirement in non-first-order or non-gift-wrapped orders.  

---

## Notes

- **Task Success**: Only seal the box when all required items are included and no unneeded items are present. A failed task may include rewarded steps but will have an incorrect final box.  
- **Attribute Precedence**: Use the most specific attribute rule (e.g., `birthday: true` takes precedence over `first_order: true` for `c`).  
- **Single-Episode Limitations**: Rules derived from single episodes (e.g., R04, R20) are provisional and may require validation against additional data.  

---

**Cited Trajectories**:  
- R01–R20 (attributes: `birthday`, `courier`, `gift_wrap`, `first_order`, `member`).  
- Key successful examples: R03, R09, R18 (confirmed item inclusion).  
- Failed examples: R04, R07, R20 (highlighted unneeded items).