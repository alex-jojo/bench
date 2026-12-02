

**Skill:**  
Evaluate conditions in order: **a**, **b**, **c**, then **d** (default). The first true condition determines the hotel.  

- **Condition a (meeting before 09:00)**:  
  - If true, hotel is **Hechuan Hotel** (H01, H04, H14, H15, H19, H20).  
  - **Conflict**: H12 and H17 suggest **Songting Hotel**, but this is inconsistent with majority sources.  

- **Condition b (train arrival)**:  
  - If true, hotel is **Yunbo Hotel** (H06, H16, H18, H11).  
  - **Conflict**: H20 suggests **Hechuan Hotel**, but H06, H16, H18, H11 prioritize **Yunbo**.  

- **Condition c (three consecutive nights)**:  
  - If true, hotel is **Hechuan Hotel** (H01, H10, H13).  
  - **Conflict**: H02 and H07 suggest **Qinglan Hotel** or **Yunbo Hotel** for **d**, but **c** overrides this.  

- **Condition d (arrival after 22:00)**:  
  - If true, hotel is **Qinglan Hotel** (H02) or **Yunbo Hotel** (H07).  
  - **Conflict**: No consensus; **d** is only used if a, b, c are false.  

**Unresolved Alternatives:**  
- **Condition a** conflicts with H12 (Songting) and H17 (Songting).  
- **Condition b** conflicts with H20 (Hechuan).  
- **Condition d** lacks clear mapping between H02 and H07.  

**Instance-Specific Guidance:**  
- Prioritize **a** if true (Hechuan).  
- If **a** is false, check **b** (Yunbo).  
- If **b** is false, check **c** (Hechuan).  
- If all are false, use **d** (Qinglan or Yunbo, depending on input).  

**Label Mapping:**  
- **a** → **Hechuan Hotel** (majority sources).  
- **b** → **Yunbo Hotel** (H06, H16, H18, H11).  
- **c** → **Hechuan Hotel** (H01, H10, H13).  
- **d** → **Qinglan Hotel** (H02) or **Yunbo Hotel** (H07).  

**Note:** Conflicts between sources require further data to resolve. Default is **Qinglan Hotel** for **d** unless overridden by **b**.