# Gift Packaging for Member Orders with Gift Wrap  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack exactly one unit of each required item for a member's order with gift wrapping enabled, then seal the box.  

## Possible Strategies  
1. **Confirm** `gift_wrap` is true and `member` is true.  
2. **Pack** items `a` (Tea), `b` (Cookies), and `f` (Extra cushioning pad) as required by gift wrapping policies.  
3. **Avoid** adding other items unless explicitly required by other attributes (e.g., `birthday` is true).  
4. **Seal** the box only after confirming exactly `a`, `b`, and `f` are included with no extras.  

## Retrieved Lessons  
- **pack-a-b-f-for-gift-wrap**: When `gift_wrap` is true, pack `a`, `b`, and `f` (Tea, Cookies, Extra cushioning pad).  
- **multi-select-gb10-r17**: If `birthday` is true, include `c` (Birthday card), but `birthday` is false here.  
- **multi-select-gb10-r05**: Member status does not add additional requirements beyond `gift_wrap`-driven items.  

## Execution Checklist  
- **Check** `gift_wrap` is true (current value: `true`).  
- **Check** `member` is true (current value: `true`).  
- **Pack** `a` (Tea) → `pack(a)`.  
- **Pack** `b` (Cookies) → `pack(b)`.  
- **Pack** `f` (Extra cushioning pad) → `pack(f)`.  
- **Verify** the box contains exactly `[a, b, f]` and no other items.  
- **Seal** the box → `seal()`.  

## Cautions  
- **Do not include** `c` (Birthday card) since `birthday` is false.  
- **Avoid** adding `d`, `e`, `x`, or `y` unless explicitly required by other attributes.  
- **Reserve one call** to seal the box after confirming all required items are included.  

Current observations and environment feedback always override this skill.