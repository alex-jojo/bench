

**Skill:**  
- If the customer is a **Member** and the order was placed on **Saturday/Sunday**, apply **"Double points"**.  
- Else if the order is a **first-time order** (zero prior completed orders) and includes a **store-brand item**, apply **"Free shipping"**.  
- Else if the merchandise subtotal is **≥ CNY 200** and includes a **store-brand item**, apply **"CNY 20 off"**.  
- Otherwise, apply **"No promotion"**.  

**Instance-specific guidance:**  
- Priority is given to **Member + weekend orders** (Double points) over first-time orders or subtotal-based promotions.  
- **Store-brand items** are critical for Free shipping (first-time orders) and CNY 20 off (subtotal ≥ 200).  
- **Unresolved alternatives:** H13 (a, e, d, b true, but correct promotion was not Free shipping) suggests potential conflicts in condition ordering, but the above rule aligns with most observed cases.  

**Supporting trajectories:**  
- H06, H05, H16: Member + weekend → Double points.  
- H01, H03, H12, H17, H20: First-time + store-brand (or subtotal ≥ 200) → Free shipping/CNY 20 off.  
- H02, H04, H08, H09: No matching conditions → No promotion.