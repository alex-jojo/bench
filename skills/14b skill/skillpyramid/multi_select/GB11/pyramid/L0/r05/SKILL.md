---
name: multi-select-gb11-r05
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules (Based on R05, profile-23)
- **Item `b` (Cookies)**: Included when `birthday=true`, `member=true`, `first_order=true`, and `courier=true`.  
- **Item `f` (Extra cushioning pad)**: Included when `courier=true` (shipping requires padding).  
- **Item `d` (Tasting sample)**: Included when `first_order=true` (possibly a welcome sample).  
- **Item `a` (Tea)**: Included when `birthday=true` and `member=true` (may be a standard birthday item for members).  

#### Packing and Sealing Procedure
1. Pack `b` (Cookies), `f` (cushioning), `d` (tasting sample), and `a` (Tea) in any order.  
2. Seal the box with `seal()` once all required items are packed.  

#### Unresolved Uncertainty
- **Untested possibilities**:  
  - Whether `birthday=true` alone (without `member=true`) triggers `a` (Tea) or `c` (Birthday card).  
  - Whether `gift_wrap=false` excludes decorative items like `e` (ribbon) or `y` (coaster).  
- **Ruled out by evidence**:  
  - `c` (Birthday card) is not required when `gift_wrap=false` (no wrapping implies no card?).  
  - `x` (Brand sticker) and `y` (Coaster) are excluded in this profile, but their inclusion conditions remain untested.  

#### Notes
- This rule applies **only to profile-23** (birthday=true, member=true, first_order=true, gift_wrap=false, courier=true).  
- A single example cannot confirm universal rules (e.g., `courier=true` → `f` is required, but other profiles may vary).  
- Alternative explanations exist (e.g., `d` may be a default item for all first orders, not just birthdays).  

Cite: R05, steps 1–5 (box contents: `["b", "f", "d", "a"]`, task_success: true).
