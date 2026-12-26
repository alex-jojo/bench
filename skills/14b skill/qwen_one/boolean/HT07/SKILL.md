

```markdown
### Skill for Hotel Selection

**Rule:**  
If the stay covers **three or more consecutive nights** **and** it's the lead guest's **first visit** to the city, choose **Yunbo Hotel**.  
Otherwise, if the lead guest arrives via **intercity train** **and** arrives **after 22:00** on the check-in date, choose **Hechuan Hotel**.  
Otherwise, if the hotel arrival is **after 22:00** on the check-in date, choose **Songting Hotel**.  
**Default:** Choose **Qinglan Hotel** if none of the above apply.

**Supporting Trajectories:**  
- **Yunbo Hotel**: H07 (3 nights + first visit), H15 (3 nights + first visit).  
- **Hechuan Hotel**: H14 (intercity train + arrival after 22:00), H17 (intercity train + arrival after 22:00).  
- **Songting Hotel**: H05 (arrival after 22:00), H08 (arrival after 22:00).  
- **Qinglan Hotel**: H01 (no conditions met), H06 (arrival before 22:00 + first visit).  

**Unresolved Alternatives:**  
- The exact interaction between **intercity train (b)** and **arrival time (d)** is not fully clarified in all cases (e.g., H05 vs H14).  
- The role of **meeting time (a)** or **travel party size (f)** remains unexplored in the current rule set.
```