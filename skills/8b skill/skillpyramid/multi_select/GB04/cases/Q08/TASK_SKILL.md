# Conditional Gift Packing for Courier & Member Profile  
  
## Purpose  
Pack exactly one unit of each required shelf item based on order attributes (courier=true, member=true) and seal the box.  
  
## Possible Strategies  
1. **Evaluate item inclusion rules** using courier and member status to determine required items.  
2. **Pack items** a (Tea), b (Cookies), f (Extra cushioning pad), d (Tasting sample), and y (Coaster) based on courier and member conditions.  
3. **Seal the box** only after confirming all required items are included and no extras are present.  
  
## Retrieved Lessons  
- **conditional-item-inclusion-based-on-attributes**: Items a (Tea) and b (Cookies) are included due to `member=true`. Item f (Extra cushioning pad) is included due to `courier=true`.  
- **multi-select-gb04-r11**: Courier-specific rules override default conditions for d (Tasting sample) and y (Coaster), requiring them when `courier=true`.  
- **multi-select-gb04-r16**: Excludes items not explicitly required by profile-specific rules, ensuring no unneeded items are added.  
  
## Execution Checklist  
- **Confirm order attributes**: `courier=true`, `member=true`, `birthday=false`, `gift_wrap=false`, `first_order=false`.  
- **Pack items**:  
  - `a` (Tea) – `member=true`  
  - `b` (Cookies) – `member=true`  
  - `f` (Extra cushioning pad) – `courier=true`  
  - `d` (Tasting sample) – `courier=true` (overrides `gift_wrap=false`)  
  - `y` (Coaster) – `courier=true`  
- **Seal the box** only after verifying the box contains exactly these items and no others.  
- **Avoid packing**:  
  - `c` (Birthday card) – `birthday=false`  
  - `e` (Decorative ribbon) – `gift_wrap=false`  
  - `x` (Brand sticker) – `first_order=false`  
  
## Cautions  
- **Courier-specific overrides**: Rules for d (Tasting sample) and y (Coaster) take precedence over default gift_wrap conditions.  
- **No extra items**: Ensure no unneeded items (e.g., `c`, `e`, `x`) are added.  
- **Single unit per item**: Pack exactly one unit of each required item; do not add duplicates.  
- **Seal only when complete**: Reserve one call to seal after confirming all required items are included.  
  
Current observations and environment feedback always override this skill.