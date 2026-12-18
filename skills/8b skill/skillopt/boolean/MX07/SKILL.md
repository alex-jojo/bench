

Ordered decisions:
1. If f is true → P0
2. Else if (e AND d) is true → P1
3. Else if (a AND b AND c) is true → P2
Default: P3

Selection: P0 if f is true; P1 if (e AND d) is true and f is false; P2 if (a AND b AND c) is true and f/e/d are false; P3 otherwise

Dependencies: f requires urgent request; e AND d require executive sender and deadline; a AND b AND c require service failure, business impact, and no workaround

State transitions: f=true → P0; (e AND d)=true → P1; (a AND b AND c)=true → P2; all false → P3
