---
name: multi-select-gb06-r15
description: |
  Skill: Gift Box Packing Rules for Profile-02
---

```markdown
### Skill: Gift Box Packing Rules for Profile-02

**Applicability:**
- **a (Tea):** Always required.  
- **b (Cookies):** Required if `member` is true.  
- **c (Birthday card):** Required if `birthday` is true.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Never required.  
- **f (Extra cushioning pad):** Never required.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Never required.  

**Packing and Sealing Procedure:**  
1. **Pack `a`** (Tea) unconditionally.  
2. **Pack `b`** (Cookies) only if `member` is true.  
3. **Pack `c`** (Birthday card) only if `birthday` is true.  
4. **Do not pack `d`, `e`, `f`, `x`, or `y`** under any conditions.  
5. **Seal** the box only when it contains exactly one unit of each required item (e.g., `a`, `b`, `c` if applicable) and no others.  

**Unresolved Uncertainty:**  
- **`e` (Decorative ribbon):** Not required in this profile, but untested in other scenarios (e.g., if `gift_wrap` is true).  
- **`f` (Extra cushioning pad):** Not required here, but untested in cases where `courier` is true.  
- **`x` (Brand sticker):** Not required here, but untested in cases where `member` is true and `gift_wrap` is true.  

**Evidence:**  
- In **R15**, `a` and `b` were packed and rewarded (required), while `c` was incorrectly packed (not required). `e`, `f`, `x` were packed but not rewarded (unneeded).  
- `c` is only required when `birthday` is true (evident from the failed seal due to inclusion).  
- `e`, `f`, `x` are never required, as their inclusion led to penalties in this profile.  
```
