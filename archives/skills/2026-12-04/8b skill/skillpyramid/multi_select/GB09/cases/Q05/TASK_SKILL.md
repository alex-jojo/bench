# Gift Box Packing Based on Order Attributes  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack exactly one unit of each required shelf item for the order based on attributes (birthday, gift_wrap, member) and seal the box.  

## Possible Strategies  
1. **Identify required items** using attribute-based rules:  
   - **Birthday card (c)**: Required if `birthday` is true.  
   - **Decorative ribbon (e)**: Required if `gift_wrap` is true.  
   - **Cookies (b)**: Required if `member` is true.  
   - **Extra cushioning pad (f)**: Required only if `courier` is true (not applicable here).  
   - **Other items (a, d, x, y)**: Not required unless explicitly tied to attributes.  

2. **Pack items** in any order, ensuring exactly one unit per required item.  
3. **Seal the box** only after confirming no extra or missing items.  

## Retrieved Lessons  
- **Attribute-based rules**:  
  - `birthday` → include `c` (Birthday card).  
  - `gift_wrap` → include `e` (Decorative ribbon).  
  - `member` → include `b` (Cookies).  
- **Avoid overpacking**: Items like `y` (Coaster) or `a` (Tea) are not required here unless explicitly confirmed.  
- **Courier dependency**: `f` (Extra cushioning pad) is excluded since `courier` is false.  

## Execution Checklist  
1. **Verify order attributes**:  
   - `birthday` is true → include `c`.  
   - `gift_wrap` is true → include `e`.  
   - `member` is true → include `b`.  
2. **Pack required items**:  
   - Call `pack("b")` for Cookies.  
   - Call `pack("c")` for Birthday card.  
   - Call `pack("e")` for Decorative ribbon.  
3. **Confirm box contents**:  
   - Ensure only `b`, `c`, and `e` are present (no extras).  
4. **Seal the box**:  
   - Call `seal()` only when the box contains exactly the required items.  

## Cautions  
- **Do not add unrequired items** (e.g., `a`, `d`, `x`, `y`).  
- **Avoid duplicates**: Each required item must appear exactly once.  
- **Seal only when complete**: Premature sealing with incomplete items will fail.  
- **Ignore ambiguous rules**: Items like `y` (Coaster) are not required here unless explicitly confirmed by additional attributes.  

Current observations and environment feedback always override this skill.