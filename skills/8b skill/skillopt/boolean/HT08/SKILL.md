

Ordered decisions:
1. If (e AND c) is true, select Hechuan Hotel
2. If (d AND NOT b) is true, select Yunbo Hotel
3. If (a AND f) is true, select Qinglan Hotel
Default: Songting Hotel

Selection constraints:
- Hechuan Hotel: requires (e AND c) AND (b=false) AND (f=false)
- Yunbo Hotel: requires (d AND NOT b) AND (e=false) AND (f=false)
- Qinglan Hotel: requires (a AND f) AND (b=true) AND (e=false)
- Songting Hotel: requires (e=true) OR (f=true) OR (b=true)

Dependencies:
- (e AND c) requires: (e=true) AND (c=true) AND (b=false) AND (f=false)
- (d AND NOT b) requires: (d=true) AND (b=false) AND (e=false) AND (f=false)
- (a AND f) requires: (a=true) AND (f=true) AND (b=true) AND (e=false)

State transitions:
- When (e AND c) is true: set label to Hechuan Hotel, override all other conditions
- When (d AND NOT b) is true: set label to Yunbo Hotel, override default
- When (a AND f) is true: set label to Qinglan Hotel, override default
