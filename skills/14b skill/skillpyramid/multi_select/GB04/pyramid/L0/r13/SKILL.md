---
name: multi-select-gb04-r13
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules (Based on R13)
- **Item a (Tea)**: Required when `birthday` is true (observed in R13).  
- **Item b (Cookies)**: Required when `birthday` is true (observed in R13).  
- **Item c (Birthday card)**: **Unconfirmed**. Not present in R13's failed box despite `birthday`=true. Could be required but untested here.  
- **Item d (Tasting sample)**: **Unconfirmed**. Present in R13's failed box, but no reward or rule established for its inclusion.  
- **Item e (Decorative ribbon)**: **Unconfirmed**. Not mentioned in R13.  
- **Item f (Extra cushioning pad)**: Likely required for `courier`=true (observed in R13).  
- **Item x (Brand sticker)**: **Unconfirmed**. Present in R13's failed box, but no reward or rule established.  
- **Item y (Coaster)**: **Unconfirmed**. Present in R13's failed box, but no reward or rule established.  

#### Packing and Sealing Procedure
1. Pack **a (Tea)** and **b (Cookies)** if `birthday`=true.  
2. Pack **f (Extra cushioning pad)** if `courier`=true.  
3. Seal the box only when all required items are present (no extra items).  

#### Unresolved Uncertainties
- **Ruled out**:  
  - `gift_wrap`=false excludes decorative ribbon (e) and brand stickers (x) in this case (observed in R13).  
- **Untested possibilities**:  
  - Whether `birthday`=true requires **c (Birthday card)** (not in R13's box).  
  - Whether `first_order`=false or `member`=false affects inclusion of **d (Tasting sample)**, **x (Brand sticker)**, or **y (Coaster)**.  

#### Notes
- **R13's failure** suggests the box contained unneeded items (e.g., **x**, **y**, **d**) or omitted required ones (e.g., **c**).  
- **Single-example limitations**: No definitive "always/never" rules can be derived. Alternative explanations (e.g., **c** being optional) remain plausible.
