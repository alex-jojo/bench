---
name: multi-select-gb09-r01
description: |
  Gift Box Packing Rules with Conditional Item Handling
---

### Gift Box Packing Rules with Conditional Item Handling

#### Applicability Rules
- **Item `a` (Tea):** Required **if** `birthday` is true.  
  *Observed in R01: birthday is true, and `a` is included.*  
  *Untested possibility: Could also depend on `gift_wrap` or other attributes.*  

- **Item `b` (Cookies):** Required **if** `gift_wrap` is false.  
  *Observed in R01: gift_wrap is false, and `b` is included.*  
  *Untested possibility: Could also depend on `birthday` or `courier`.*  

- **Items `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `x` (Brand sticker), `y` (Coaster):**  
  *Not included in R01. No evidence to establish rules. Could be excluded by default or depend on untested attributes.*  

#### Packing & Sealing Procedure
1. Pack `a` (Tea) if `birthday` is true.  
2. [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]  
3. Pack `b` (Cookies) if `gift_wrap` is false.  
4. Seal the box **only** when it contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Item `b`** may depend on attributes other than `gift_wrap` (e.g., `courier` or `birthday`).  
- **Items `c`, `d`, `e`, `x`, `y`** have no confirmed inclusion/exclusion rules.  
- **Rule exclusivity:** No evidence to confirm whether items depend on **exactly two** attributes (as per policy).  

#### Cited Evidence
- **R01:** Task success with box `["a", "f", "b"]` under `birthday=true`, `gift_wrap=false`, `courier=true`.  
- **No contradictions** in this single example; all rules are untested.
