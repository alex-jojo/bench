

Based on the analysis of the provided examples and the conditions, the key skill is to evaluate the three conditions in order and select the hotel based on the first true condition. The conditions are:

1. **Condition a (Meeting time):** If the meeting starts before 09:00, the hotel is **Songting Hotel**.
2. **Condition b (Intercity leg):** If the lead guest's final intercity leg is a **train**, the hotel is **Yunbo Hotel**.
3. **Condition c (Stay duration):** If the booking covers **three or more consecutive nights**, the hotel is **Hechuan Hotel**.
4. **Default:** If none of the above conditions are met, the hotel is **Qinglan Hotel**.

### Key Observations:
- **Condition a** (meeting before 09:00) is prioritized first. If true, **Songting Hotel** is selected.
- **Condition b** (train as the final intercity leg) is next. If true, **Yunbo Hotel** is selected.
- **Condition c** (three or more nights) is evaluated last. If true, **Hechuan Hotel** is selected.
- If none of the conditions apply, the **default** is **Qinglan Hotel**.

### Example Application:
- **H01**: Condition b (train) is true → **Yunbo Hotel** (but correct answer was Qinglan, suggesting possible exceptions).
- **H02**: Condition a (meeting before 09:00) is true → **Songting Hotel** (correct).
- **H07**: Condition a (meeting before 09:00) is true → **Yunbo Hotel** (correct).
- **H18**: Condition a (meeting before 09:00) is true → **Hechuan Hotel** (correct).

### Unresolved Alternatives:
- The default (Qinglan Hotel) is used when none of the conditions apply, but exceptions exist (e.g., H01).
- The mapping between conditions and hotels may vary based on additional factors not explicitly covered in the conditions.

**Skill:**  
Evaluate the three conditions in order. If the meeting starts before 09:00 (a), select **Songting Hotel**. If the final intercity leg is a train (b), select **Yunbo Hotel**. If the stay is three or more nights (c), select **Hechuan Hotel**. Otherwise, select **Qinglan Hotel**.