# Attribute-Based Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on the current order attributes and seal the box.

## Possible Strategies
1. **Identify required items** using the order attributes: `birthday`, `first_order`, and `member`.
2. **Pack each required item** once, ensuring no extra items are included.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-packing**: Maps attributes to items (e.g., `first_order` → `a`, `b`, `d`; `birthday` → `c`; `member` → `a`, `b`, `f`, `x`).
- **multi-select-gb06-r05**: Confirms `a`, `b`, `c`, `e`, `f`, and `x` are required under specific conditions.
- **multi-select-gb06-r04**: Indicates `x` is required when `courier` is true, but `courier` is false here.

## Execution Checklist
1. **Check attributes**: `birthday` is true → pack `c` (Birthday card).  
   `first_order` is true → pack `a` (Tea), `b` (Cookies), `d` (Tasting sample).  
   `member` is true → pack `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad), `x` (Brand sticker).  
2. **Pack items**:  
   - `a` (Tea)  
   - `b` (Cookies)  
   - `c` (Birthday card)  
   - `d` (Tasting sample)  
   - `f` (Extra cushioning pad)  
   - `x` (Brand sticker)  
3. **Seal the box**: Confirm the box contains exactly one unit of each required item and no extras.

## Cautions
- **Policy consistency**: The store’s fixed policy may differ from expectations; attributes don’t always directly map to items.  
- **Unresolved items**: `e` (Decorative ribbon) and `y` (Coaster) are untested and may not be required.  
- **Overlap**: Items like `a` and `b` are required by multiple attributes but are packed only once.

Current observations and environment feedback always override this skill.