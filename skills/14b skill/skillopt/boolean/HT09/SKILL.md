

**Hotel Selection Rules with Exclusions**

### Ordered Conditions
1. **Early Meeting (a)**: If the meeting starts strictly before 09:00 on the morning after check-in → **Hechuan Hotel**. *Excludes Songting and Yunbo.*
2. **Three Consecutive Nights (c)**: If booking covers ≥3 nights → **Hechuan Hotel**.
3. **Late Arrival with Group Travel (d AND f)**: If arrival ≥22:00 on check-in *and* ≥2 people → **Songting Hotel**.
4. **Train as Final Leg (b)**: If lead guest's final intercity leg is a train → **Hechuan Hotel**.
5. **First Visit with Group (e AND f)**: If first visit *and* ≥2 people → **Qinglan Hotel**.

### Default
- If none of the above apply → **Yunbo Hotel**.

### Exclusions
- When **a** is true, **Songting** and **Yunbo** are invalid.
- When **d** is true, **Yunbo** is invalid.
- When **e AND f** is true, **Yunbo** is invalid.
- In the default case, **Qinglan** is excluded.
