

**Ordered Decision Rules**
1. If **a = true** (meeting starts <09:00) → **Songting Hotel**
2. If **d = true** (arrival ≥22:00) AND **a = false** → **Yunbo Hotel**
3. If **b = true** (train arrival) → **Yunbo Hotel**
4. If **e = true** (first visit) AND **f = true** (≥2 travelers) → **Qinglan Hotel**
5. If **c = true** (≥3 nights) AND **f = true** (≥2 travelers) → **Hechuan Hotel**
6. Default: **Qinglan Hotel**

**Exceptions:**
- Hechuan Hotel is excluded when a = true (covered by rule 1)
- Hechuan Hotel is excluded when b = true (covered by rule 3)
