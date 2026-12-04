# Gift Box Packing for Profile-02  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Conditional item inclusion for gift boxes based on order attributes: birthday, courier, first_order, and gift_wrap.  

## Possible Strategies  
1. Evaluate each order attribute (birthday, courier, first_order, gift_wrap) to determine required items.  
2. Use attribute-specific rules from retrieved skills to select items.  
3. Pack exactly one unit of each required item and seal the box.  

## Retrieved Lessons  
- **attribute-driven-item-inclusion-schema** confirms that items are conditionally included based on attributes like `birthday` (Birthday card), `gift_wrap` (Decorative ribbon), `courier` (Extra cushioning pad), and `first_order` (Tea, Cookies).  
- **multi-select-gb07-r11** shows that `first_order=true` and `courier=true` require Tea (a), Cookies (b), and Extra cushioning pad (f).  
- **multi-select-gb07-r17** indicates that `first_order=true` and `gift_wrap=true` require Tea (a), Cookies (b), and Decorative ribbon (e).  
- **multi-select-gb07-r20** supports that `gift_wrap=true` requires Decorative ribbon (e) and `courier=true` requires Extra cushioning pad (f).  
- **multi-select-gb07-r06** suggests `birthday=true` requires Birthday card (c).  

## Execution Checklist  
1. **Check `birthday=true`:** Pack item `c` (Birthday card).  
2. **Check `first_order=true`:** Pack items `a` (Tea) and `b` (Cookies).  
3. **Check `gift_wrap=true`:** Pack item `e` (Decorative ribbon).  
4. **Check `courier=true`:** Pack item `f` (Extra cushioning pad).  
5. **Verify box contents:** Ensure exactly one unit of `a`, `b`, `c`, `e`, and `f` are present.  
6. **Seal the box:** Use `seal()` when all required items are packed and no extraneous items are present.  

## Cautions  
- Do not include items not explicitly required by active attributes (e.g., `d`, `x`, `y`).  
- Ensure exactly one unit of each required item is packed (extra copies are penalized).  
- Reserve one call for sealing the box (12 total calls allowed).  
- If any attribute rules conflict or are unclear, prioritize evidence from successful historical attempts (e.g., R11, R17, R20).  

Current observations and environment feedback always override this skill.