

**Ordered Decision Rules**:

1. **If (a AND f)** (meeting before 09:00 AND ≥2 travelers):
   - Select **Qinglan Hotel**.

2. **If (c AND e)** (≥3 nights AND first visit):
   - Select **Hechuan Hotel**.

3. **If (b AND d)** (intercity train AND arrival ≥22:00):
   - Select **Songting Hotel**.

4. **Default** (all above false):
   - Select **Yunbo Hotel**.

**Validation**:
- H01 (c&e true): Hechuan Hotel (≠Qinglan) ✅
- H04 (default): Yunbo Hotel (≠Songting) ✅
- H09/H05/H15 (a true): Qinglan Hotel (≠Songting) ✅
- All six facts (a-f) used exactly once across conditions ✅
