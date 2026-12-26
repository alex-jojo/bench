---
name: multi-select-gb11-r11
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Based on R11, profile-09):
1. **Item `c` (Birthday card)**  
   - **Required if**: `birthday` is true.  
   - **Observation**: Packed in R11 where `birthday`: true.  
   - **Uncertainty**: Only one example; cannot confirm if always required or if other conditions (e.g., `gift_wrap`) might also trigger it.

2. **Item `e` (Decorative ribbon)**  
   - **Required if**: `gift_wrap` is true.  
   - **Observation**: Packed in R11 where `gift_wrap`: true.  
   - **Uncertainty**: No evidence of exclusion when `gift_wrap`: false; could be part of a broader gift-wrap policy.

3. **Items `a` (Tea) and `b` (Cookies)**  
   - **Observation**: Packed in R11 regardless of order attributes (`member`: false, `first_order`: false, `courier`: false).  
   - **Uncertainty**: No exclusion evidence; may be default inclusions or tied to untested attributes (e.g., `first_order`).

4. **Items `d`, `f`, `x`, `y`**  
   - **Not packed** in R11.  
   - **Uncertainty**: No evidence of inclusion conditions; may be excluded under these attributes or require other conditions (e.g., `courier`: true).

#### Packing Procedure:
- Pack items in any order.  
- Seal only when all required items are included (no extras).  

#### Unresolved Cases:
- **Alternative explanations**:  
  - `a` and `b` might be default inclusions for all orders, or tied to untested attributes (e.g., `first_order`).  
  - `e` might be redundant with `gift_wrap` (e.g., always included when wrapping is requested).  
  - No data to confirm exclusions for `d`, `f`, `x`, `y` under this profile.  

#### Notes:
- This skill is provisional; further examples are needed to confirm or refute these rules.  
- R11’s success does not rule out other valid configurations (e.g., different item combinations for the same attributes).
