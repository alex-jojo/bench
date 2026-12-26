# Gift Box Conditional Pack  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift Box Packing with Conditional Item Selection based on order attributes (birthday, courier, member).  

## Possible Strategies  
Evaluate each shelf item against order attributes using the store's policy that ties items to up to two attributes. Prioritize required items based on profile flags and pack exactly one unit of each.  

## Retrieved Lessons  
- **multi-select-gb10-r01**: Birthday and courier flags trigger specific item inclusion (c and f).  
- **multi-select-gb10-r16**: Member status may influence item selection (no direct rules confirmed).  
- **multi-select-gb10-r18**: Profile-specific rules for courier and birthday (c and f required).  

## Execution Checklist  
1. **Interpret order attributes**:  
   - `birthday`: true → require item `c` (Birthday card).  
   - `courier`: true → require item `f` (Extra cushioning pad).  
   - `member`: true → no confirmed item requirements in retrieved skills.  

2. **Apply packing policy**:  
   - Pack `c` (Birthday card) exactly once (via reused skill).  
   - Pack `f` (Extra cushioning pad) exactly once (via reused skill).  
   - Avoid packing items not tied to confirmed attributes (e.g., `a`, `b`, `d`, `e`, `x`, `y`).  

3. **Seal the box**:  
   - Confirm box contains only `c` and `f` (no extras).  
   - Call `seal()` only when requirements are fully satisfied.  

## Cautions  
- Avoid over-packing (e.g., items like `a`, `b`, or `y` may be unneeded).  
- Ensure no items are missed based on attribute combinations (e.g., `member` has no confirmed rules).  
- Seal only after verifying exact compliance with required items.  

Current observations and environment feedback always override this skill.