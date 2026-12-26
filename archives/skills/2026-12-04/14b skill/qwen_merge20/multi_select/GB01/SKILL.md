

```markdown
# Gift-Packing Skill (Instance: GB01)

## Conditional Item Inclusion Rules

### Confirmed Requirements
- **c (Birthday card)**: Always required when `birthday` is **true**.  
  *Evidence*: R01, R04, R05, R08, R12, R13, R17, R19 all confirm inclusion when `birthday: true`.

- **f (Extra cushioning pad)**: Always required when `courier` is **true**.  
  *Evidence*: R01, R05, R07, R10, R13, R15, R17, R20 consistently show inclusion for courier delivery.

- **e (Decorative ribbon)**: Required when `gift_wrap` is **true**.  
  *Evidence*: R05, R07, R09, R10, R12, R13, R16, R17 show inclusion for gift-wrapped orders. Task failure in R05 may indicate overpacking, but no other evidence contradicts this rule.

- **d (Tasting sample)**: Required when `first_order` is **true**.  
  *Evidence*: R06, R12, R16, R19 include it for first-time customers. Task failure in R06 may indicate overpacking, but no other evidence contradicts this rule.

### Provisional Requirements (Single Example Evidence)
- **b (Cookies)**: Likely required when `member` is **true** or `first_order` is **true**.  
  *Evidence*: R01, R03, R08, R12, R13, R16, R17, R19 show inclusion under these conditions. Uncertainty remains due to conflicting examples (e.g., R03 failed with `member: true` but included `b`, R15 failed with `member: true` but included `b`).

- **a (Tea)**: Likely required when `member` is **true** or `first_order` is **true**.  
  *Evidence*: R01, R03, R08, R12, R13, R16, R17, R19 show inclusion under these conditions. Uncertainty remains due to conflicting examples (e.g., R03 failed with `member: true` but included `a`, R15 failed with `member: true` but included `a`).

- **x (Brand sticker)**: Likely unneeded when `courier` is **true** or `gift_wrap` is **false**.  
  *Evidence*: R03, R11, R13, R15 show it was packed but unrewarded under these conditions. No evidence of inclusion under other attributes.

- **y (Coaster)**: No confirmed inclusion or exclusion.  
  *Evidence*: Never included in any trajectory. No rule established.

### Excluded Items (No Evidence of Inclusion)
- **x (Brand sticker)**, **y (Coaster)**, **d (Tasting sample)**, **e (Decorative ribbon)**, **f (Extra cushioning pad)**: Not required when their associated attributes are **false**.  
  *Evidence*: R03 (x, y), R15 (d), R19 (f), R11 (x) show these items were packed but unrewarded, indicating they are unneeded under those conditions.

---

## Packing and Sealing Procedure

### Step-by-Step Execution
1. **Check Order Attributes**:  
   - Determine values of `birthday`, `courier`, `gift_wrap`, `first_order`, and `member`.

2. **Pack Required Items**:
   - **Always pack**:  
     - `c` if `birthday: true`.  
     - `f` if `courier: true`.  
   - **Conditionally pack**:  
     - `e` if `gift_wrap: true`.  
     - `d` if `first_order: true`.  
     - `b` and `a` if `member: true` **or** `first_order: true`.  
     - Avoid `x` and `y` unless attributes like `member: true` and `gift_wrap: true` are confirmed (untested, but observed as unneeded in most cases).

3. **Avoid Unneeded Items**:  
   - Exclude `x` and `y` unless untested conditions (e.g., `member: true` and `gift_wrap: true`) are confirmed.  
   - Exclude `d` and `e` if their associated attributes are **false** (e.g., `first_order: false` or `gift_wrap: false`).

4. **Seal the Box**:  
   - Only call `seal()` when the box contains **exactly one unit of each required item** and **no unneeded items**.  
   - Do **not** include extra copies of any item (e.g., multiple `a` or `b`).

---

## Unresolved Uncertainties

- **a (Tea) and b (Cookies)**:  
  - Their inclusion may depend on `member` or `first_order`, but no definitive rule exists due to conflicting examples (e.g., R03 and R15 failed with these items included).  
  - Task failure in R03 and R15 may indicate they are unneeded in some cases, but no conclusive evidence.

- **x (Brand sticker) and y (Coaster)**:  
  - No evidence confirms or rules out their inclusion under any attributes. They were never rewarded in any trajectory, suggesting they are unneeded.

- **d (Tasting sample) and e (Decorative ribbon)**:  
  - Task failures in R06 and R05 may indicate overpacking, but no other examples exist to confirm if they are required under their associated attributes.

- **Interaction of Attributes**:  
  - No evidence confirms whether items like `a` or `b` are required under combinations of attributes (e.g., `member: true` + `first_order: true`).

---

## Notes
- This skill is based on **20 trajectories** with **mixed success/failure outcomes**.  
- Confirmed rules are supported by **multiple trajectories**, while provisional rules are based on **single examples**.  
- Avoid including items like `x` and `y` unless untested conditions are confirmed (e.g., `member: true` and `gift_wrap: true`).  
- Always verify the box contains **exactly one unit of each required item** before sealing.
```