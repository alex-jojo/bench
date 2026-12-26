---
name: multi-select-gb03-r17
description: |
  Skill: Gift Box Packing Conditions
---

### Skill: Gift Box Packing Conditions

**Applicability Rules**  
- **Item 'c' (Birthday card):** Required **if** `birthday` is true.  
  - *Evidence:* In R17, `birthday` is true, but 'c' was omitted from the sealed box, leading to task failure.  
  - *Uncertainty:* No other examples confirm this rule, but absence in a successful case (if available) would rule it out.  

- **Item 'f' (Extra cushioning pad):** Required **if** `courier` is true.  
  - *Evidence:* In R17, `courier` is true, and 'f' was included.  
  - *Uncertainty:* Could also depend on other attributes (e.g., `first_order`), but no data supports this.  

- **Item 'x' (Brand sticker):** Always required.  
  - *Evidence:* Included in R17, but task failed, suggesting it might be unnecessary. However, no evidence rules it out.  
  - *Uncertainty:* Could be conditional on unobserved attributes (e.g., `member`).  

**Packing & Sealing Procedure**  
1. Pack items based on the above rules.  
2. Seal when the box contains exactly the required items (no extras, no omissions).  
3. Verify that all required items are included and no unneeded items are present.  

**Unresolved Uncertainty**  
- **Items 'a', 'b', 'd', 'e', 'y':** No clear inclusion conditions are established. Their presence/absence in R17 (e.g., 'd' and 'e' were included despite `gift_wrap` being false) suggests alternative rules, but insufficient data to confirm.  
- **Item 'c':** Absence in R17 may indicate a rule (birthday → 'c'), but a single example cannot confirm this as a universal rule.  

**Citations**  
- R17: Task failure due to missing 'c' (birthday card) and inclusion of unverified items like 'd' and 'e'.
