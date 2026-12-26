---
name: multi-select-gb12-r14
description: |
  Skill: Gift Packing for Order Attributes
---

```markdown
### Skill: Gift Packing for Order Attributes

#### Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Not required (untested possibility; evidence does not confirm inclusion).  
- **d (Tasting sample)**: Uncertain; included in this case but no attribute rules are confirmed.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Not required (untested possibility; evidence does not confirm inclusion).  
- **x (Brand sticker)**: Not required (untested possibility; evidence does not confirm inclusion).  
- **y (Coaster)**: Not required (untested possibility; evidence does not confirm inclusion).  

#### Packing and Sealing Procedure
1. **Pack items** based on the order attributes:  
   - If `gift_wrap` is true, include `e`.  
   - If `first_order` is true, include `a` and `b`.  
   - Include `d` if no attribute rules are confirmed.  
2. **Seal** the box when it contains exactly one unit of each required item (e.g., `a`, `b`, `e`, `d`) and no other items.  

#### Unresolved Uncertainties
- **c (Birthday card)**: Not included in this case despite `birthday` being true.  
- **d (Tasting sample)**: Included without clear attribute rules.  
- **f, x, y**: Not included in this case, but no rules are confirmed.  

#### Evidence
- **R14**: Successful packing of `b`, `d`, `e`, `a` when `gift_wrap` and `first_order` are true.  
- **Constraints**: A single example cannot establish universal rules; alternative explanations (e.g., `d` being optional) remain possible.  
```
