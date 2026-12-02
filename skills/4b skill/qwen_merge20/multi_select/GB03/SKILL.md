

# Gift Packing Skill for Profile-03

## Applicability

- **a (Tea)**: Required if `birthday` is true and `gift_wrap` is false, or `courier` is true, or `first_order` is true, or `member` is true, or `first_order` and `member` are true.  
- **b (Cookies)**: Same as a.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `first_order` is true, or `courier` is true, or `birthday` is true. **Uncertain** when `gift_wrap` is false (conflict between R01 and R13).  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true, or `courier` is true, or `birthday` is true. **Uncertain** when `birthday` is true (conflict between R17 and R19).  
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true, or `courier` is true, or `first_order` is true. **Uncertain** when `first_order` is true (conflict between R06 and R18).  
- **x (Brand sticker)**: Not required in any case.  
- **y (Coaster)**: Required if `gift_wrap` is true.  

## Packing and Sealing Procedure

1. **Pack** items based on the following conditions:  
   - If `birthday` is true, pack **c**.  
   - If `gift_wrap` is true, pack **e** and **y**.  
   - If `courier` is true, pack **e** and **f**.  
   - If `first_order` is true, pack **d** and **a** (if applicable).  
   - If `member` is true, pack **a** and **b** (if applicable).  
   - If `courier` is true and `first_order` is true, pack **d**.  

2. **Do not pack** **x** or **y** unless explicitly required by other attributes (e.g., `gift_wrap`).  

3. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty

- **d (Tasting sample)**: Conflicting evidence exists between R01 (not required when `gift_wrap` is false) and R13 (required when `birthday` is true).  
- **e (Decorative ribbon)**: Conflicting evidence exists between R17 (required when `birthday` is true) and R19 (required when `gift_wrap` is true).  
- **f (Extra cushioning pad)**: Conflicting evidence exists between R06 (required when `first_order` is true) and R18 (not required when `first_order` is true).  
- **y (Coaster)**: Conflicting evidence exists between R13 (not required when `gift_wrap` is false) and R19 (required when `gift_wrap` is true).  

## Policy Notes

- Each item is required based on at most two attributes.  
- Overlapping conditions (e.g., `first_order` and `member`) may trigger multiple rules.  
- Failed submissions are not definitive evidence of incorrect rules.  

## Example Application

For an order with `birthday`=true, `gift_wrap`=false, `courier`=true, `first_order`=true, `member`=true:  
- Pack **a**, **b**, **c**, **d**, **e**, **f**, **y**.  
- Seal only after confirming all items are present once.  

This skill synthesizes the most consistent rules from the sources while acknowledging unresolved conflicts and uncertainties.