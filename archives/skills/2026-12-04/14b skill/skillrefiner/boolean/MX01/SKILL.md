## Email priority classification

### Public task structure
Conditions:
1. (a AND b AND c) → P0
2. d → P1
3. (e OR f) → P2
Default: P3

### Key rules
- P0 requires simultaneous service failure (a), business impact (b), and no workaround (c)
- P1 is triggered by any explicit deadline (d), regardless of other factors
- P2 applies when there's an executive sender (e) or explicit urgency request (f), but only if higher-priority conditions (1 and 2) are false
- P3 is the default when none of the above apply