

**Decision Policy:**  
1. **If** the booking covers **at least three consecutive nights** (c = true), **select Hechuan Hotel**.  
2. **If** the lead guest arrives **at or after 22:00 on the check-in date** (d = true) **and** the trip includes **at least two people** (f = true), **select Yunbo Hotel**.  
3. **If** the first meeting starts **strictly before 09:00** (a = true), the lead guest arrives via **train** (b = true), and this is the lead guest's **first visit** (e = true), **select Songting Hotel**.  
4. **Default:** If none of the above apply, **select Qinglan Hotel**.  

**Rationale:**  
- **Condition 1 (c → Hechuan):** Supported by HT11-005 and HT11-006, where three-night stays consistently triggered Hechuan.  
- **Condition 2 (d AND f → Yunbo):** HT11-006’s correct cases involved d = true (arrival after 22:00) and f = true (≥2 travelers), aligning with Yunbo.  
- **Condition 3 (a AND b AND e → Songting):** HT11-002’s rejection of Qinglan when a, b, and e were true suggests Songting as an alternative.  
- **Default (Qinglan):** Covers unobserved scenarios (e.g., d = false, c = false, or e = false).  

**Uncertainty:**  
- **Condition 3’s exclusivity:** No explicit evidence confirms Songting is correct under a, b, and e. The rule assumes this based on HT11-002’s rejection of Qinglan.  
- **Interaction of e and f:** Not all combinations (e.g., e = true, f = false) are tested, but the policy uses each fact exactly once as required.