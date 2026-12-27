

### Skill: Hotel Selection Based on Travel Conditions

**Rule:**  
If the lead guest arrives by **train** (condition `b` is true), select **Yunbo Hotel**.  
If the lead guest is visiting the city for the **first time** (`e` is true) and arrives **at or after 22:00** on the check-in date (`d` is true), select **Songting Hotel**.  
If the meeting starts **before 09:00** on the day after check-in (`a` is true), select **Hechuan Hotel**.  
Otherwise, select **Qinglan Hotel**.

---

### Explanation:

- **Train Arrival (`b`)**: When the lead guest arrives by train (high-speed or conventional), the hotel is **Yunbo Hotel**. This is supported by cases like H01, H02, H11, and H16.
  
- **First Visit + Late Arrival (`e` and `d`)**: If the guest is visiting the city for the first time and arrives after 22:00, **Songting Hotel** is chosen. This applies to H01, H08, H09, H10, and H20.

- **Early Meeting (`a`)**: If the meeting starts before 09:00, **Hechuan Hotel** is selected. This is seen in H16 and H17.

- **Default**: When none of the above conditions apply, **Qinglan Hotel** is the default choice. This fits cases like H14 and H13.

---

### Unresolved Alternatives:
- Cases where the lead guest arrives by **coach** (e.g., H12) or **flight** (e.g., H05) may require different rules, but the current skill does not address these scenarios explicitly.  
- The default rule (Qinglan Hotel) is applied when all conditions are false, but the exact logic for this fallback is not fully tested in the provided examples.  

This skill leverages the most consistent patterns from the examples to determine the correct hotel based on the lead guest’s travel conditions.