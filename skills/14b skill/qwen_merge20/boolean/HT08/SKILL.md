

# Merged Decision Procedure for Hotel Selection

## Ordered Conditions and Hotel Mapping
Evaluate conditions in this priority order. The first true condition determines the hotel. If all are false, use the **default: Qinglan Hotel**.

1. **Condition a**: If the first meeting starts strictly before 09:00 on the morning after check-in (e.g., 08:59)  
   - **Select: Hechuan Hotel** (H08, H19)  
   - **Conflict**: H02, H14, H15 suggest Songting Hotel, but H04 and H05 show Songting is incorrect when combined with other conditions (e.g., b, c).  

2. **Condition b AND d**: If the lead guest arrives by train (b = true) **and** arrival is ≥22:00 on check-in date (d = true)  
   - **Select: Yunbo Hotel** (H01, H03)  
   - **Conflict**: H20 suggests d = true → Qinglan Hotel, but this is inconsistent with H01/H03.  

3. **Condition c AND d**: If the stay includes ≥3 consecutive nights (c = true) **and** arrival is ≥22:00 on check-in date (d = true)  
   - **Select: Hechuan Hotel** (H10)  
   - **Conflict**: H06 suggests c = true and e = false → Songting Hotel, but this is untested in combination with d.  

4. **Condition b AND c**: If the final intercity leg is a train (b = true) **and** stay includes ≥3 nights (c = true)  
   - **Select: Hechuan Hotel** (H11, H13)  
   - **Conflict**: H17 shows b, c, e = true → incorrect selection of Yunbo Hotel, suggesting c might prioritize Hechuan over e.  

5. **Condition e AND a**: If first visit (e = true) **and** meeting starts before 09:00 (a = true)  
   - **Select: Yunbo Hotel** (H05)  
   - **Conflict**: H05’s incorrect Songting submission implies a and e may map to Yunbo, but this is untested in isolation.  

6. **Condition c AND e**: If ≥3 nights (c = true) **and** first visit (e = true)  
   - **Unresolved**: No definitive mapping (H07).  

## Default Hotel
- **Qinglan Hotel** is used if all conditions are false.  
- **Conflict**: H12 and H18 suggest Qinglan is incorrect when d = true, but this is ambiguous.  

## Key Conflicts
- **Condition a** maps to **Hechuan** (H08, H19) or **Songting** (H02, H14, H15) depending on other conditions.  
- **Condition d** may map to **Yunbo** (H01, H03) or **Qinglan** (H20).  
- **Condition e** (first visit) is inconsistently mapped (H05, H07).  

## Instance-Specific Guidance
- Prioritize **b AND d** (train + late arrival) → **Yunbo Hotel**.  
- If **a** is true, **Hechuan Hotel** is safer than Songting (H08, H19).  
- Avoid **Qinglan Hotel** when **d** is true (H18).  
- Default to **Qinglan Hotel** only if all conditions are explicitly false.  

## Unresolved Alternatives
- **Condition a** mapping to Songting/Hechuan/Qinglan remains ambiguous.  
- **Condition d** mapping to Yunbo/Qinglan is unresolved.  
- **Condition e** interaction with other conditions (e.g., a, c) is untested.