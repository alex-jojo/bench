---
name: multi-select-gb05-r08
description: |
  Gift Box Packing Rules Based on Order Attributes (reused from attribute-to-item-mapping)
---

### Skill: Gift Box Packing Rules Based on Order Attributes (reused from attribute-to-item-mapping)

#### Applicability Rules
- **Item d (Tasting sample)**: Required when `gift_wrap` is true.  
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **Item f (Extra cushioning pad)**: Required when `courier` is true.  
- **Item b (Cookies)**: Required when `first_order` is true.  
- **Item a (Tea)**: Required when `first_order` is true.  

#### Packing and Sealing Procedure
1. **[reuse skill: attribute-to-item-mapping | when: order attributes are evaluated | provides: conditional item inclusion logic]**  
2. **Pack items** based on the mapped attribute requirements.  
3. **Seal** the box only after confirming all required items are included and no extras are present.
