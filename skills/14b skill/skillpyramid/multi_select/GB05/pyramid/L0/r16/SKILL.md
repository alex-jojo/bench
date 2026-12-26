---
name: multi-select-gb05-r16
description: |
  Provisional Gift-Packing Skill (Instance-specific, based on R16)
---

### Provisional Gift-Packing Skill (Instance-specific, based on R16)

#### **Item Inclusion Conditions**
- **c (Birthday card)**  
  ✅ **Always required** when `birthday` is true (observed in R16, task failed despite inclusion).  
  *Observation*: Packed in R16 (successful step reward), but task failed, suggesting other missing/incorrect items.  

- **f (Extra cushioning pad)**  
  ❓ **Unconfirmed**. Packed in R16 but task failed. May be optional or context-dependent (e.g., `gift_wrap` or `courier`).  
  *Observation*: No evidence of necessity; absence of `e` (Decorative ribbon) might be critical for gift wrap.  

- **a (Tea), b (Cookies), d (Tasting sample)**  
  ❓ **Unconfirmed**. Packed in R16 but task failed. May be irrelevant to profile attributes (`first_order`, `gift_wrap`).  
  *Observation*: No reward for sealing implies incorrect final composition.  

- **e (Decorative ribbon), x (Brand sticker), y (Coaster)**  
  ❓ **Untested**. Not packed in R16. Could be required for `gift_wrap` (e) or `first_order` (y).  

#### **Packing Procedure**
1. Pack `c` (Birthday card) if `birthday` is true.  
2. Avoid unconfirmed items (e.g., `a`, `b`, `d`) unless validated by additional examples.  
3. Seal only after verifying all required items (unknown in this case).  

#### **Unresolved Uncertainty**
- **Critical missing item**: No evidence confirms what item(s) were omitted in R16 (e.g., `e` for gift wrap).  
- **Alternative explanations**: Task failure may stem from missing items (e.g., `e`) or overpacking (e.g., `a`, `b`, `d`).  
- **Policy ambiguity**: No rule links `first_order` or `courier` to specific items (e.g., `y` for first orders).  

#### **Cited Trajectory**
- **R16**: Task failed with box `["c", "f", "a", "d", "b"]` under profile `birthday: true, first_order: true, gift_wrap: true`.  

> ⚠️ This skill is provisional. A single example cannot establish always/never rules. Further data is needed to resolve conflicts (e.g., `e` vs. `f` for gift wrap).
