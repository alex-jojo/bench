

# Gift Box Packing Skill (Final Synthesis)

## Application Procedure
1. **Check order attributes**: Confirm `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`.
2. **Pack required items** based on the following rules:
   - **a (Tea)**: Required if `gift_wrap` is true, `first_order` is true, or `member` is true.
   - **b (Cookies)**: Required if `gift_wrap` is true, `first_order` is true, or `member` is true.
   - **c (Birthday card)**: Required if `birthday` is true.
   - **d (Tasting sample)**: Required if `gift_wrap` is false or `first_order` is true.
   - **e (Decorative ribbon)**: Required if `gift_wrap` is true.
   - **f (Extra cushioning pad)**: Required if `gift_wrap` is true or `courier` is true.
   - **x (Brand sticker)**: Required if `member` is true.
   - **y (Coaster)**: Required if `courier` is true.
3. **Seal the box** only when it contains exactly the required items (no extras, no omissions).

## Conditional Rules
- **a (Tea)**: Always required if `gift_wrap`, `first_order`, or `member` is true.  
- **b (Cookies)**: Always required if `gift_wrap`, `first_order`, or `member` is true.  
- **c (Birthday card)**: Always required if `birthday` is true.  
- **d (Tasting sample)**: Required if `gift_wrap` is false **or** `first_order` is true.  
- **e (Decorative ribbon)**: Always required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true **or** `courier` is true.  
- **x (Brand sticker)**: Always required if `member` is true.  
- **y (Coaster)**: Always required if `courier` is true.  

## Unresolved Cases
- **d (Tasting sample)**: Conflicting evidence in R01 (gift_wrap=true, d=excluded) and R02 (gift_wrap=false, d=included).  
- **a (Tea)**: Unconfirmed dependency on `member` (R02) vs. `gift_wrap` (R01).  
- **b (Cookies)**: Unconfirmed dependency on `member` (R05) vs. `gift_wrap` (R03).  
- **y (Coaster)**: In R01, included when `courier`=true but unrewarded (evidence rules out necessity).  

## Resolved Conflicts
- **e (Decorative ribbon)**: Confirmed as required when `gift_wrap`=true (R07 failure due to absence).  
- **f (Extra cushioning pad)**: Confirmed as required when `gift_wrap`=true or `courier`=true (R06, R07, R08).  
- **c (Birthday card)**: Confirmed as required when `birthday`=true (R01, R03, R05, R11, R17).  

## Key Constraints
- Items cannot be removed once packed.  
- Only one `seal()` call is allowed after confirming all required items.  
- Failed submissions do not invalidate rules for other cases.  

## Cited Evidence
- **R01**: `gift_wrap`=true → a, f included; e excluded (conflict resolved via R07).  
- **R07**: `gift_wrap`=true → e required (confirmed).  
- **R08**: `courier`=true → f included (confirmed).  
- **R11**: `birthday`=true → c required (confirmed).  
- **R17**: `gift_wrap`=true → a, b, d, e, f included (confirmed).  

This skill synthesizes all observed rules, prioritizes confirmed conditions, and preserves unresolved ambiguities for future validation.