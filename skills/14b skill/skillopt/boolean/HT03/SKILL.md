

**Hotel Selection Rules**

1. If **d** (arrival at or after 22:00 on check-in date) is true AND **a** is false AND **c** is false → select **Yunbo Hotel**
2. If **e** (first visit) is true → select **Songting Hotel**
3. If **b** (train as final leg) is true AND **a** is false → select **Yunbo Hotel**
4. If **b** (train) is true AND **a** is true → default to **Songting Hotel**
5. Default (if all above are false) → select **Songting Hotel**

**Exclusion Rules**

- **Hechuan Hotel** is invalid for all conditions and the default (support_count=4)
- If **a** (meeting before 09:00) is true → exclude **Yunbo Hotel**
- If **b** (train as final leg) is true → exclude **Qinglan Hotel**, **Songting Hotel**
- If **c** (≥3 nights) is true → exclude **Yunbo Hotel**
- If **e** (first visit) is true → exclude **Qinglan Hotel** (conflict resolved in favor of e→Songting)
