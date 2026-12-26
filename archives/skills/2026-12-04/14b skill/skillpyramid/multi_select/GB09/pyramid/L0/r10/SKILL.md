---
name: multi-select-gb09-r10
description: |
  Gift Packing Skill (Provisional)
---

### Gift Packing Skill (Provisional)

#### Item Inclusion Rules  
- **c (Birthday card)**: Required when `birthday` is **true** (confirmed in R10).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is **true** (confirmed in R10).  
- **f (Extra cushioning pad)**: Required when `courier` is **true** (confirmed in R10).  
- **d (Tasting sample)**: Possibly required when `gift_wrap` is **true** (observed in R10, but no alternative evidence to confirm or rule out).  

#### Unresolved Cases  
- **a (Tea)** and **b (Cookies)**: Included in R10, but no attributes directly link them to the observed conditions. Their inclusion may depend on untested factors (e.g., `member`, `first_order`, or unspecified defaults).  
- **x (Brand sticker)** and **y (Coaster)**: Not present in R10, but their exclusion cannot be confirmed due to lack of contrasting examples.  

#### Procedure  
1. Pack **c** if `birthday` is true.  
2. Pack **e** and **d** if `gift_wrap` is true.  
3. Pack **f** if `courier` is true.  
4. Seal the box after adding required items.  

#### Notes  
- **R10** provides no evidence for or against **a** and **b** being required by attributes.  
- **Unresolved alternatives**: Could **a** and **b** be standard items for all orders? Or are they tied to `member` or `first_order`? Further data is needed.  

---  
**Cited Trajectory**: R10 (successful, includes items a–f).
