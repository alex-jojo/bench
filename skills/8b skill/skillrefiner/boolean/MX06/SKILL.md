The email priority classification is determined by the following ordered conditions:

1. If 'no workaround available' (c) is true, assign P0.
2. If an explicit deadline (d) is present and the sender is an executive (e) or an explicit urgent request (f) is made, assign P2.
3. If the customer's business is affected (b) and a service failure (a) is reported, assign P1.
Default: P3.

Conditions are evaluated in order, and the first true condition determines the priority. All six facts (a-f) are used exactly once across the conditions.