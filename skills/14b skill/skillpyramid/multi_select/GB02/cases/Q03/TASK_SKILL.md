# Gift Box Packing for Birthday First-Order Members  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack items required by birthday, first_order, and member attributes while adhering to the store's fixed policy of including items based on at most two attributes per item.  

## Possible Strategies  
1. Use attribute-based inclusion rules from retrieved skills for birthday (c), first_order (a, b), and member (a, b).  
2. Avoid items not explicitly required by the current order attributes.  
3. Do not include decorative ribbon (e) or cushioning pad (f) since gift_wrap and courier are false.  

## Retrieved Lessons  
- **multi-select-gb02-r18**: Birthday orders require item c (Birthday card). First-order members require items a (Tea) and b (Cookies).  
- **multi-select-gb02-r10**: First_order = true mandates items a and b. Birthday = true mandates item c.  
- **multi-select-gb02-r15**: Exclude items d, x, y unless explicitly required (not the case here).  

## Execution Checklist  
1. Confirm `birthday` = true → pack **c** (Birthday card).  
2. Confirm `first_order` = true and `member` = true → pack **a** (Tea) and **b** (Cookies).  
3. Verify `gift_wrap` = false and `courier` = false → exclude **e** and **f**.  
4. Ensure no other items (d, x, y) are added.  
5. Seal the box only when exactly one unit of a, b, and c are present.  

## Cautions  
- Strictly follow the two-attribute maximum rule: items a, b, and c are required by combinations of first_order, member, and birthday attributes.  
- Do not assume inclusion of e or f without gift_wrap or courier = true.  
- Failures may occur if extra items are accidentally packed or if sealing is done prematurely.  

Current observations and environment feedback always override this skill.