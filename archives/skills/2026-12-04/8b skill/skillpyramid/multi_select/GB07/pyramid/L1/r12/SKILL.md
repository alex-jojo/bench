---
name: gift-box-packing-rules
description: |
  Skill for packing gift boxes based on order attributes using conditional item inclusion
---

### Skill: Gift Box Packing Rules

#### Applicability Rules
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
  - *Evidence*: In R12, `birthday` is true, but the final box lacks `c`, leading to task failure. A successful box must include `c` for birthday orders.  

- **Item a (Tea)**: Required **if** `first_order` is true **or** `member` is true.  
  - *Evidence*: In R12, `first_order` and `member` are false, yet `a` was packed (reward 1). This suggests an untested possibility that `a` might be required for other conditions (e.g., gift_wrap).  

- **Item b (Cookies)**: Required **if** `first_order` is true **or** `member` is true.  
  - *Evidence*: Similar to `a`, `b` was packed (reward 1) despite `first_order` and `member` being false. This could indicate an untested rule or an error in the packing process.  

- **Item e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  - *Evidence*: In R12, `gift_wrap` is false, but `e` was packed (reward 0). This suggests `e` might be included for other reasons (e.g., birthday) or is an error.  

- **Item f (Extra cushioning pad)**: Required **if** `courier` is true.  
  - *Evidence*: In R12, `courier` is false, but `f` was packed (reward 0). This could indicate an untested rule or an error.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack item c]
2. [reuse skill: conditional-item-inclusion | when: first_order or member is true | provides: pack item a]
3. [reuse skill: conditional-item-inclusion | when: first_order or member is true | provides: pack item b]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item e]
5. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack item f]
6. Avoid packing **y** and **d** unless explicitly required by other attributes (untested).  
7. Call `seal()` only when the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- **Items a, b, e, f, y, d**: Their inclusion in R12 may reflect untested rules (e.g., `a`/`b` for birthday, `e` for first_order) or errors. No other trajectories confirm or refute these patterns.  
- **Item c**: Confirmed as required for `birthday` = true, but no evidence of exclusion for `birthday` = false.  

#### Cited Evidence
- **R12**: Final box includes `e`, `a`, `b`, `f`, `y`, `d` but lacks `c`, leading to task failure.  
- **Reward 0** for `e`, `f`, `y`, and `d` suggests they are not required for the given attributes.
