---
name: OD-od10-h02
description: |
  **Skill:**
---

**Skill:**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), apply **Free shipping**. This is supported by trajectory H02, where `e` (store-brand item) and `f` (Saturday) were true, but "Double points" was incorrectly selected. The correct promotion for this combination is **Free shipping**.  

**Unresolved alternatives:**  
- Other conditions (e.g., `a` and `d` for "Double points" or `b` and `c` for "CNY 20 off") are untested in this case.  
- The exact mapping of conditions to labels remains partially unknown, but the evidence rules out "Double points" for this scenario.  

**Future guidance:**  
Prioritize checking for `e` (store-brand item) and `f` (weekend) first, as their combination triggers **Free shipping**. If these are false, evaluate other condition pairs (e.g., `a` with `d`, or `b` with `c`) based on available facts.
