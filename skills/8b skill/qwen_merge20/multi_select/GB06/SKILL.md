

```markdown
# Gift Box Packing Skill (Finalized)

## Applicability Rules
- **a (Tea)**: Required if `first_order` is true **or** `gift_wrap` is true.  
  - *Evidence*: Packaged in R03 (first_order=true), R06 (gift_wrap=true), and R15 (member=true).  
  - *Unresolved*: Could also depend on `member` status (R15).  

- **b (Cookies)**: Required if `first_order` is true **or** `gift_wrap` is true.  
  - *Evidence*: Packaged in R03 (first_order=true), R06 (gift_wrap=true), and R15 (member=true).  
  - *Unresolved*: Could also depend on `member` status (R15).  

- **c (Birthday card)**: Required **if** `birthday` is true.  
  - *Evidence*: Packaged in R03 (birthday=true), R07 (birthday=true), and R19 (birthday=true).  
  - *Rules Out*: Not required when `birthday` is false (R02, R10).  

- **d (Tasting sample)**: Required if `first_order` is true **and** `gift_wrap` is false.  
  - *Evidence*: Packaged in R05 (first_order=true, gift_wrap=false).  
  - *Rules Out*: Not required when `gift_wrap` is true (R06).  

- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  - *Evidence*: Packaged in R02 (gift_wrap=true), R06 (gift_wrap=true), and R07 (gift_wrap=true).  
  - *Rules Out*: Not required when `gift_wrap` is false (R01, R03, R10).  

- **f (Extra cushioning pad)**: Required **if** `courier` is true.  
  - *Evidence*: Packaged in R06 (courier=true).  
  - *Rules Out*: Not required when `courier` is true in R03 (omitted, task failed).  

- **x (Brand sticker)**: Required if `member` is true **or** `first_order` is true.  
  - *Evidence*: Packaged in R03 (member=true), R05 (member=true), and R15 (member=true).  
  - *Unresolved*: Could also depend on `courier` (R05).  

- **y (Coaster)**: Required **if** `courier` is true.  
  - *Evidence*: Omitted in R06 (courier=true, task failed), suggesting it may be required.  
  - *Unresolved*: No confirmed evidence; could depend on `courier` or `gift_wrap`.  

## Packing & Sealing Procedure
1. **Pack** the following items based on their conditions:  
   - Pack `a` and `b` if `first_order` is true **or** `gift_wrap` is true.  
   - Pack `c` if `birthday` is true.  
   - Pack `d` if `first_order` is true **and** `gift_wrap` is false.  
   - Pack `e` if `gift_wrap` is true.  
   - Pack `f` if `courier` is true.  
   - Pack `x` if `member` is true **or** `first_order` is true.  
   - Pack `y` if `courier` is true (tentative rule).  

2. **Avoid** packing items not required by the above conditions.  
3. **Seal** the box **only** when it contains exactly the required items (no extras, no omissions).  

## Unresolved Cases
- **Item `f` (Extra cushioning pad):** Conflicting evidence in R03 (courier=true, omitted) and R06 (courier=true, included).  
- **Item `y` (Coaster):** No confirmed inclusion or exclusion under `courier` = true.  
- **Item `x` (Brand sticker):** Could depend on `courier` or other untested attributes.  
- **Item `d` (Tasting sample):** May require additional conditions (e.g., `member`) not fully observed.  

## Conflict Resolution
- **`e` (Ribbon) and `gift_wrap`:** Confirmed rule in R02, R06, R07; no conflicting evidence.  
- **`c` (Birthday card) and `birthday`:** Confirmed rule in R03, R07, R19; no conflicting evidence.  
- **`a`/`b` and `first_order`/`gift_wrap`:** Overlapping conditions; pack if **either** is true.  
- **`f` and `courier`:** Conflicting outcomes in R03 and R06; treat as unresolved.  

## Notes
- The policy allows up to two attributes per item. For example, `a`/`b` may depend on `first_order` or `gift_wrap`.  
- A failed task (e.g., R03) indicates **missing items** (e.g., `c`, `f`) or **extras** (e.g., `e` when `gift_wrap` is false).  
- Use the `pack` tool for each required item, then call `seal` when the box contains exactly the required items.  
``` 

This skill synthesizes all 20 sources into a structured, executable guide. It resolves conflicts by prioritizing confirmed evidence (e.g., `c` for `birthday`, `e` for `gift_wrap`) while clearly marking unresolved cases (e.g., `f` for `courier`, `y` for `courier`). The procedure ensures the agent packs only required items and seals only when the box is correct.