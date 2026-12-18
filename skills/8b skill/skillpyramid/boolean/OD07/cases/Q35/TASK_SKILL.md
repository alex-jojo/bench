# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating order conditions in a specified priority order, applying the first true condition's associated promotion, and defaulting to "No promotion" if none apply.

## Possible Strategies
1. **Check for Saturday orders (f)**: If true, apply "CNY 20 off" (confirmed by OD-od07-h09) unless overridden by higher-priority conditions.
2. **Evaluate subtotal ≥ CNY 200 (d)**: If true, consider "CNY 20 off" or "Free shipping" (as seen in OD-od07-h02 and OD-od07-h19), but only if earlier conditions are false.
3. **Verify store-brand items (e)**: If true, check if "Free shipping" applies (as in OD-od07-h14), but prioritize earlier conditions.
4. **Default to "No promotion"**: If all conditions are false.

## Retrieved Lessons
- **Saturday orders (f)**: Directly map to "CNY 20 off" (OD-od07-h09) and may conflict with subtotal-based promotions (OD-od07-h19). Prioritize f over d or e.
- **Subtotal ≥ CNY 200 (d)**: Often linked to "CNY 20 off" (OD-od07-h02), but requires confirmation of condition order.
- **Store-brand items (e)**: May trigger "Free shipping" (OD-od07-h14) if combined with f, but only if earlier conditions fail.
- **Membership status (b)**: Irrelevant here (customer is a "Regular customer"), but could influence promotions in other cases (OD-od07-h10).

## Execution Checklist
1. **Check order day (f)**: Is the order placed on Saturday?  
   - Yes → Apply **"CNY 20 off"** (per OD-od07-h09).  
   - No → Proceed to next condition.  
2. **Check subtotal (d)**: Is the subtotal ≥ CNY 200?  
   - Yes → Consider **"CNY 20 off"** or **"Free shipping"** (but "CNY 20 off" takes priority if f is false).  
   - No → Proceed to next condition.  
3. **Check store-brand items (e)**: Does the order include store-brand items?  
   - Yes → Consider **"Free shipping"** (if f is false and d is false).  
   - No → Default to **"No promotion"**.  

## Cautions
- **Saturday orders (f)** may conflict with subtotal-based promotions (e.g., "CNY 20 off" vs. "Free shipping"). Always prioritize f if true.  
- **Store-brand items (e)** require explicit confirmation in order data.  
- **Default to "No promotion"** only if all conditions (f, d, e) are false.  
- Avoid assuming condition order unless explicitly stated in the task structure.  

Current observations and environment feedback always override this skill.