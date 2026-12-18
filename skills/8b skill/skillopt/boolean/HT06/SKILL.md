

Ordered decisions: If (b AND f) → Qinglan Hotel; Else if (a AND e) → Songting Hotel; Else if (c AND d) → Yunbo Hotel; Else → Hechuan Hotel

Selection:
- Qinglan Hotel: requires (b AND f) and excludes a, c, e
- Songting Hotel: requires (a AND e) and excludes b, c, f
- Yunbo Hotel: requires (c AND d) and excludes a, b, e, f
- Hechuan Hotel: requires no conditions and excludes all other cases

Dependencies:
- (b AND f): train travel with at least two people → Qinglan
- (a AND e): meeting before 09:00 and first visit → Songting
- (c AND d): three consecutive nights and arrival after 22:00 → Yunbo
- Default: Hechuan Hotel if none of the above apply
