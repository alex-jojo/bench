# Gift Box Packing Rules for Gift Wrap Orders

## Purpose
Determine which shelf items are required for gift wrapping based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate order attributes: `gift_wrap` is true, so apply rules for gift wrapping.
2. Pack items based on:
   - `e` (Decorative ribbon) required if `gift_wrap` is true (confirmed by multiple historical records)
   - `y` (Coaster) may be required for gift wrap but has conflicting evidence
   - Avoid items not explicitly tied to `gift_wrap` or other attributes

## Retrieved Lessons
- **e (Decorative ribbon)**: Required for gift wrap (confirmed in R10, R11, R04)
- **y (Coaster)**: Packed in gift wrap scenarios but with inconsistent rewards (R11, R16)
- **f (Extra cushioning pad)**: Only required for courier delivery (R02, R16)
- **d (Tasting sample)**: Required for gift wrap in some records but not all (R10, R11)

## Execution Checklist
1. **Check `gift_wrap` status**: Confirmed true
2. **Pack required items**:
   - `e` (Decorative ribbon) - Mandatory for gift wrap
   - `y` (Coaster) - Consider based on historical patterns but verify
3. **Avoid unneeded items**:
   - Skip `a`, `b`, `c`, `d`, `f`, `x` unless explicitly required by other attributes
4. **Seal when**:
   - Box contains exactly one unit of every required item
   - No unneeded items are present

## Cautions
- **Item `y`**: May be included based on historical patterns but lacks definitive rule
- **Item `d`**: Required in some gift wrap scenarios but not all
- **Item `f`**: Only add if `courier` is true (not applicable here)
- **Avoid overpacking**: Stick to items explicitly tied to `gift_wrap` or other confirmed attributes

Current observations and environment feedback always override this skill.