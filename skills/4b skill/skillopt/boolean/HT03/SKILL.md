

If a is true (meeting before 09:00), select Songting Hotel.
If b is true (train arrival), select Yunbo Hotel.
If c is true (3+ nights), select Songting Hotel.
If d is true (arrival ≥22:00), select Qinglan Hotel.
If e is true (first visit), select Songting Hotel.
If b is true and e is false, select Yunbo Hotel.
If d is true and c is true, select Qinglan Hotel.
Default: Qinglan Hotel.

Evaluate conditions in order: a → b → c → d → e → f. First true condition determines hotel. Default is used if all conditions false.

If e = true AND b = true AND d = true, then Songting Hotel

If d = true AND c = true, select Qinglan Hotel.
