

### Skill: Hotel Selection Based on Arrival Time, Traveler Count, and First Visit Status

**Rule:**  
If the lead guest arrives at or after 22:00 on the check-in date **and** the trip includes **at least two people**, the hotel is **Songting Hotel**.  
If the lead guest arrives at or after 22:00 on the check-in date **but** the trip includes **only one person**, the hotel is **Hechuan Hotel**.  
If this is the lead guest's **first visit** to the city, the hotel is **Yunbo Hotel**.  
Otherwise, the default is **Qinglan Hotel**.

---

**Instance-Specific Guidance:**  
- **Arrival Time (d):** Critical for determining Songting or Hechuan.  
- **Traveler Count (f):** Influences whether Songting or Hechuan is chosen.  
- **First Visit (e):** Overrides other conditions if true.  

**Unresolved Alternatives:**  
- Conflicts arise when **d** and **e** are both true (e.g., H17), where the first true condition (d) leads to Hechuan, but the first visit (e) might suggest Yunbo. This ambiguity requires further data to resolve.  

**Supporting Trajectories:**  
- **H05, H06, H08, H13:** d true + f true → Songting.  
- **H19:** d true + f false → Hechuan.  
- **H07, H15, H17:** e true → Yunbo (with exceptions like H17).  
- **H01:** All conditions false → Qinglan.  

**Final Rule Summary:**  
- **Songting Hotel** when d is true and f is true.  
- **Hechuan Hotel** when d is true and f is false.  
- **Yunbo Hotel** when e is true.  
- **Qinglan Hotel** otherwise.