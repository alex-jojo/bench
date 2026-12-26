---
name: state-prediction-r10-h19
description: |
  Skill: Toggle Track Between Inspection Pair Stations When Direct, Else Add Track to Connect to Pair
---

### Skill: Toggle Track Between Inspection Pair Stations When Direct, Else Add Track to Connect to Pair

**Observations from Trajectory H19:**
- **K2 (CD):**  
  - **Before Step 1:** CD is **direct** (present). Pressing K2 **removes** CD.  
  - **Before Step 3:** CD is **disconnected** (absent). Pressing K2 **adds BC** (not CD).  
  - **Before Step 5:** CD is **disconnected** (absent). Pressing K2 **removes DE** (unrelated).  

- **K1 (AB):**  
  - **Before Step 2:** AB is **indirect** (connected via D-E). Pressing K1 **adds BD** (connects B to D).  

- **K3 (BE):**  
  - **Before Step 4:** BE is **direct** (present). Pressing K3 **adds AC** (unrelated to BE).  

**Supported Rules:**  
- **When the inspection pair is directly connected**, pressing the button **removes the track** between them (e.g., K2 on CD in Step 1).  
- **When the inspection pair is disconnected**, the button press **adds a track** that connects one station in the pair to another station (e.g., K1 adds BD to connect B to D, K2 adds BC to connect B to C).  

**Unresolved Cases:**  
- **K3 (BE)** when direct: Pressing it **adds AC** instead of removing BE. This contradicts the "remove direct track" rule.  
- **K2 (CD)** when disconnected: It adds BC (Step 3) or removes DE (Step 5), showing inconsistent behavior.  

**Conclusion:**  
The skill holds for **direct pairs** (remove track) and **disconnected pairs** (add a track connecting one pair station to another). However, the exact track added in disconnected cases is **not determined** by the inspection pair alone. The **K3 (BE)** case remains unexplained and requires further data.  

**Cited Trajectory:** H19 (Steps 1–5).
