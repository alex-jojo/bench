# Gift Box Policy Adapter  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Conditional item selection and sealing for gift boxes based on order attributes (birthday, courier, member) using delegated packing rules.  

## Possible Strategies  
1. Use core-packing-rules to handle birthday (c), courier (f), and gift_wrap (e) requirements.  
2. Use profile-specific rules (e.g., multi-select-gb01-r03) to handle member-triggered items (a, b).  
3. Validate that no extraneous items (d, x, y) are included.  

## Retrieved Lessons  
- **core-packing-rules**: Automatically includes c (birthday), e (gift_wrap), and f (courier) based on order attributes.  
- **multi-select-gb01-r03**: Packs a (Tea) and b (Cookies) when `member` is true.  
- **multi-select-gb01-r15**: Confirms `f` (Extra cushioning pad) is required for `courier` deliveries.  

## Execution Checklist  
1. Confirm order attributes: `birthday`=true, `courier`=true, `member`=true.  
2. Apply core-packing-rules:  
   - Pack **c** (Birthday card) for `birthday`=true.  
   - Pack **f** (Extra cushioning pad) for `courier`=true.  
3. Apply member-specific rules:  
   - Pack **a** (Tea) and **b** (Cookies) for `member`=true.  
4. Ensure no other items (d, x, y, e) are included unless explicitly required.  
5. Seal the box when exactly one unit of a, b, c, f is present and no extraneous items.  

## Cautions  
- Do not add items like `e` (Decorative ribbon) or `d` (Tasting sample) unless `gift_wrap`=true or other explicit rules apply.  
- Verify attribute combinations (e.g., `member` and `courier` both true) to avoid missing required items.  
- Ensure sealing occurs only after all required items are packed and no duplicates exist.  

Current observations and environment feedback always override this skill.