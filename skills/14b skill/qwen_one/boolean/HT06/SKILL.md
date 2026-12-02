

```markdown
# Skill for Hotel Selection

**Rule:**  
If the lead guest arrives by **train** (high-speed or conventional) **and** the booking covers **at least three consecutive nights**, select **Qinglan Hotel**.  
If the lead guest is on their **first visit** to the city **and** arrives at the hotel **at or after 22:00 on the check-in date**, select **Yunbo Hotel**.  
If the **first meeting** starts **strictly before 09:00** on the day after check-in **and** the lead guest is visiting for the first time or with others, select **Songting Hotel**.  
Otherwise, select **Hechuan Hotel**.

**Supporting Trajectories:**  
- **Qinglan Hotel**: H02 (train + 3 nights), H10 (train + late arrival), H20 (train + 3 nights).  
- **Yunbo Hotel**: H05 (first visit + late arrival), H11 (first visit + train + late arrival).  
- **Songting Hotel**: H03 (early meeting + first visit).  
- **Hechuan Hotel**: H07 (first visit + 2 travelers), H14 (first visit + early meeting).  

**Unresolved Alternatives:**  
- Cases where **e (first visit)** and **d (late arrival)** conflict with other conditions (e.g., H06) may require further refinement.  
- The interaction between **a (early meeting)** and **f (multiple travelers)** remains ambiguous in some cases.  
```