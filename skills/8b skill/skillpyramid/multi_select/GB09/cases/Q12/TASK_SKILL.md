# Gift Box Packing for First-Time Courier Order  
  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  
  
## Purpose  
Pack exactly one unit of each required item for a first-time courier order with no birthday or gift wrap indications, following attribute-based inclusion rules.  
  
## Possible Strategies  
1. Pack **Cookies (b)** and **Tea (a)** due to `first_order` being true  
2. Include **Extra cushioning pad (f)** due to `courier` being true  
3. Exclude all items dependent on `birthday` or `gift_wrap` (both false)  
4. Verify no other items are added to the box  
  
## Retrieved Lessons  
- **gift-box-packing-rules** confirms:  
  - `first_order` requires Cookies (b) and Tea (a)  
  - `courier` requires Extra cushioning pad (f)  
  - `birthday`/`gift_wrap` dependencies are inactive  
  - No other items are required for this attribute combination  
  
## Execution Checklist  
- **Pack Cookies (b)**  
- **Pack Tea (a)**  
- **Pack Extra cushioning pad (f)**  
- **Seal** the box after confirming exactly three items (no more, no less)  
  
## Cautions  
- Do not include items dependent on `birthday` or `gift_wrap` (e.g., Birthday card, Decorative ribbon, Coaster)  
- Verify no extra units of required items are added  
- Ensure sealing occurs only when the box contains exactly three items  
- Avoid packing items not explicitly required by the current attribute combination  
  
Current observations and environment feedback always override this skill.