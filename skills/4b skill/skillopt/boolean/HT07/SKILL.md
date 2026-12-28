

If a is true (meeting before 09:00) → Songting Hotel
If b is true (train) → Qinglan Hotel
If c is true (3 nights) → Yunbo Hotel
If d is true (arrival after 22:00) → Hechuan Hotel
If e is true (first visit) → Hechuan Hotel
Default: Qinglan Hotel

Condition evaluation order: a → b → c → d → e → default. First true condition determines label. All conditions false → default (Qinglan Hotel).

Dependencies: 
- a: meeting before 09:00 (excludes 09:00 and later)
- b: train travel (excludes flight, car, bus)
- c: 3+ nights (excludes 2 nights)
- d: arrival after 22:00 (excludes earlier times)
- e: first visit to destination
- default: all conditions false
