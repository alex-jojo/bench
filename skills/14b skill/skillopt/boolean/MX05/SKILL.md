

**Ordered Conditions for Priority Labels**

1. **P0**: (a AND b AND f) → Service failure + business impact + explicit urgency
2. **P1**: (d AND e) OR (e AND (b OR c)) OR (c AND f) → Deadline with executive sender OR executive with business/workaround issues OR workaround + urgency
3. **P2**: (b AND c AND d) OR c → Business impact + no workaround + deadline OR standalone no workaround
Default: **P3** (no conditions met)

**Fact Usage Constraints**

- a (service failure), b (business impact), f (urgency request) used in P0
- d (deadline), e (executive) used in P1
- b (business impact), c (no workaround), d (deadline) used in P2
- All six facts (a-f) are used exactly once across conditions
