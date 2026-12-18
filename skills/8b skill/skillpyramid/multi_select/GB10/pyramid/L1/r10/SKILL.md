---
name: multi-select-gb10-r10
description: |
  Skill: Gift Box Packing Policy for Profile-28 with gift_wrap reuse
---

### Skill: Gift Box Packing Policy for Profile-28

#### Applicability Rules
- **Item `a` (Tea)**: Required when `first_order` is true.  
- **Item `b` (Cookies)**: Required when `first_order` is true.  
- **Item `f` (Extra cushioning pad)**: Required when `courier` is true.  
- **Item `c` (Birthday card)**: Never required when `birthday` is false.  
- **Item `e` (Decorative ribbon)**: Untested possibility; may or may not be required when `gift_wrap` is true.  
- **Items `d`, `x`, `y`**: No observed inclusion in this case; could depend on untested combinations of attributes (e.g., `member`, `gift_wrap`, or interactions with `first_order`).  

#### Packing and Sealing Procedure
1. **Check** if `gift_wrap` is true.  
2. **[reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f]**  
3. **If `first_order` is true and `gift_wrap` is false**:  
   - **Pack `b` (Cookies)**  
   - **Pack `a` (Tea)**  
4. **If `courier` is true and `gift_wrap` is false**:  
   - **Pack `f` (Extra cushioning pad)**  
5. **Seal** the box only after confirming the box contains exactly the required items (no extra or missing units).  

#### Unresolved Uncertainty
- **Item `e` (Decorative ribbon)**: The evidence does not confirm whether `gift_wrap` requires it. In this case, `gift_wrap` was true, but `e` was not included. This could indicate an alternative rule (e.g., `gift_wrap` requires `e` only if `member` is true) or a mistake in the recorded attempt.  
- **Items `d`, `x`, `y`**: No observed inclusion in this case, but their inclusion could depend on untested attribute combinations. For example, `x` (Brand sticker) might be required for `member`-true orders, or `y` (Coaster) might be tied to `courier`-true orders.  

#### Cited Evidence
- **Trajectory R10**:  
  - `first_order` = true, `courier` = true, `gift_wrap` = true.  
  - Final box: `["b", "a", "f"]`.  
  - `c` (Birthday card) and `e` (Decorative ribbon) were excluded despite `gift_wrap` being true.  

#### Notes
- This skill is provisional and applies only to the observed conditions in R10.  
- A single example cannot establish universal rules (e.g., `gift_wrap` may require `e` in other profiles).  
- Unsuccessful attempts are not provided, so constraints from errors are not applicable here.
