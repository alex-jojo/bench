

# Gift Packing Skill: GB05

## Applicability
- **a (Tea)**: Required when `first_order` is true, `member` is true, `gift_wrap` is true, or `birthday` is true.  
- **b (Cookies)**: Required when `first_order` is true, `member` is true, `gift_wrap` is true, or `birthday` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `courier` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Required when `member` is true or `courier` is true.  
- **y (Coaster)**: Required when `courier` is false.  

## Packing and Sealing Procedure
1. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
2. **Pack** `x` (Brand sticker) if `member` is true or `courier` is true.  
3. **Pack** `c` (Birthday card) if `birthday` is true.  
4. **Pack** `d` (Tasting sample) if `courier` is true.  
5. **Pack** `f` (Extra cushioning pad) if `courier` is true.  
6. **Pack** `a` (Tea) if `first_order` is true, `member` is true, `gift_wrap` is true, or `birthday` is true.  
7. **Pack** `b` (Cookies) if `first_order` is true, `member` is true, `gift_wrap` is true, or `birthday` is true.  
8. **Pack** `y` (Coaster) if `courier` is false.  
9. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.  

## Unresolved Uncertainty
- **a (Tea)**: May be required under conditions not explicitly tied to the five attributes (e.g., `first_order` or `member`), but no evidence confirms this.  
- **d (Tasting sample)**: Required when `courier` is true, but its inclusion may depend on unobserved attributes (e.g., `member` or `first_order`).  
- **y (Coaster)**: Required when `courier` is false, but its exclusion in some cases may depend on unobserved attributes (e.g., `gift_wrap`).  

## Evidence
- **R01**: Sealed box contained `a`, `y`, `b`, `e`, `d` (task_success: false). `e` (gift_wrap: true) and `x` (member: true) were missing, leading to failure.  
- **R02**: Successful packing of `e`, `c`, `b`, `d`, and `a` under `birthday: true`, `first_order: true`, `courier: true`.  
- **R07**: `e` (Decorative ribbon) was required when `gift_wrap` is false, but this is conflicting with other sources.  
- **R18**: `y` (Coaster) was not required when `courier` is true, but this is evidence against that outcome.  

## Policy Notes
- **Always required**: `e` (gift_wrap), `x` (member or courier), `c` (birthday), `d` (courier), `f` (courier), `y` (courier false).  
- **Never required**: `a`, `b`, `c`, `d`, `y` in this profile (based on conflicting evidence).  
- **Unverified**: `a` (Tea), `d` (Tasting sample), `y` (Coaster) may be required under other conditions not observed in this profile.  

## Completion
Call `seal()` only after the box contains exactly one unit of each required item and no extras. Packing order is unrestricted. Reserve one call to finish. The final grade is hidden during the current episode.