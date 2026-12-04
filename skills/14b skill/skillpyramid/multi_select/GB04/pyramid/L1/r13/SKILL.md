---
name: multi-select-gb04-r13
description: |
  Gift Packing Skill for Profile-17
---

### Gift Packing Skill for Profile-17

#### Applicability Rules (Provisional)
- **Item a (Tea):** Likely required when `birthday` is true (observed in R13, reward=1 for first pack).  
- **Item b (Cookies):** Likely required when `birthday` is true (observed in R13, reward=1 for first pack).  
- **Item c (Birthday card):** Handled by [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: inclusion of item c].  
- **Item f (Extra cushioning pad):** Possibly required when `courier` is true (packed in R13, but task failed—unclear if this was correct).  
- **Items x (Brand sticker), y (Coaster), d (Tasting sample):** Likely not required (packed in R13 with reward=0, suggesting they were unneeded).  

#### Procedure
1. Pack **a (Tea)** and **b (Cookies)** if `birthday` is true.  
2. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: inclusion of item c].  
3. Pack **f (Extra cushioning pad)** if `courier` is true (tentative, based on R13).  
4. Avoid **x, y, d** unless evidence for their inclusion exists.  
5. Seal the box only when all required items are present and no extras.  

#### Uncertainty
- **Item c (Birthday card):** Delegation to atomic skill confirms inclusion logic; absence in R13 (failed task) no longer raises uncertainty about this rule.  
- **Item f (Extra cushioning pad):** Packed in R13 (courier=true) but task failed—could be a required item or an error.  
- **Items x, y, d:** No evidence supports their inclusion in this profile.  

#### Cited Evidence
- R13: `birthday`=true, `courier`=true; packed [x, f, a, b, y, d], task_success=false.  
- Rewards: a and b earned 1 point (likely required), x, y, d earned 0 (likely unneeded).  

> Note: This skill is provisional. Additional examples are needed to confirm rules for f and to rule out alternative explanations (e.g., `first_order` or `member` influencing inclusion).
