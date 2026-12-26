

Ordered Decision: If (a AND f) is true → Songting Hotel; else if (d AND b) is true → Hechuan Hotel; else if (e AND c) is true → Yunbo Hotel; else default Qinglan Hotel.

Dependency: Hotel selection evaluates (a AND f) first, then (d AND b), then (e AND c), with Qinglan Hotel as the default when all conditions are false.

Selection Rule: Each condition uses unique facts (a,f; d,b; e,c). Qinglan Hotel is the fallback when no conditions are met, overriding previous assumptions about Songting as default.
