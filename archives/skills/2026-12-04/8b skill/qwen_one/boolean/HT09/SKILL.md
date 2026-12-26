

**Skill for Hotel Selection:**

1. **Priority Rule (a > b > c):**  
   - **First Check:** If the first meeting starts **strictly before 09:00** (a = true), select **Songting Hotel**.  
   - **Second Check:** If the lead guest arrives via **train** (b = true), select **Qinglan Hotel**.  
   - **Third Check:** If the stay includes **three or more consecutive nights** (c = true), select **Yunbo Hotel**.  
   - **Default:** If none of the above apply, select **Hechuan Hotel**.

2. **Unresolved Alternatives:**  
   - Cases where **a = true** but the correct hotel is not **Songting** (e.g., H03) suggest additional factors (e.g., arrival time, number of people) may influence the choice.  
   - **Train arrival (b)** sometimes maps to **Yunbo** (e.g., H07) or **Qinglan** (e.g., H01), requiring further refinement.  
   - **Three-night stays (c)** often map to **Yunbo**, but exceptions exist (e.g., H18).  

**Guidance:**  
- Prioritize **a** (meeting time) first.  
- Use **b** (train arrival) as a secondary condition.  
- Apply **c** (night count) only if a and b are false.  
- Default to **Hechuan** when all conditions fail, but verify for edge cases.  

**Example Mapping:**  
- **H01:** a = false, b = true → **Qinglan Hotel** (correct).  
- **H02:** a = true → **Songting Hotel** (correct).  
- **H03:** a = true → **Songting Hotel** (incorrect, suggesting additional constraints).  
- **H07:** a = true, b = true → **Yunbo Hotel** (correct, overriding a).  
- **H18:** c = true → **Hechuan Hotel** (correct, overriding a and b).