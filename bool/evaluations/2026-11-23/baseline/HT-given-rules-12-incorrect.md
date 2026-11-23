# HT hotel selection | Given Rules | Incorrect submissions

12 incorrect submissions out of 144. The index shows the scored submission and expected hotel. Each case below includes the complete system and user messages from the evaluation.

| Case | Submitted | Expected |
| --- | --- | --- |
| [HT01/Q04](#ht01-q04) | Songting Hotel | Yunbo Hotel |
| [HT03/Q06](#ht03-q06) | Yunbo Hotel | Qinglan Hotel |
| [HT07/Q03](#ht07-q03) | Songting Hotel | Qinglan Hotel |
| [HT07/Q06](#ht07-q06) | Qinglan Hotel | Hechuan Hotel |
| [HT08/Q05](#ht08-q05) | Songting Hotel | Yunbo Hotel |
| [HT08/Q12](#ht08-q12) | Qinglan Hotel | Yunbo Hotel |
| [HT09/Q06](#ht09-q06) | Qinglan Hotel | Songting Hotel |
| [HT09/Q10](#ht09-q10) | Songting Hotel | Hechuan Hotel |
| [HT09/Q11](#ht09-q11) | Songting Hotel | Yunbo Hotel |
| [HT11/Q06](#ht11-q06) | Songting Hotel | Yunbo Hotel |
| [HT11/Q10](#ht11-q10) | Songting Hotel | Yunbo Hotel |
| [HT12/Q01](#ht12-q01) | Qinglan Hotel | Songting Hotel |

## HT01-Q04

Submitted hotel | Expected hotel
--- | ---
Songting Hotel | Yunbo Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If a AND d, choose Songting Hotel.
2. If b AND f, choose Yunbo Hotel.
3. If c AND e, choose Hechuan Hotel.
If none of these conditions holds, choose Qinglan Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The party has 2 travelers in total, including the lead guest. The lead guest is visiting the city for the first time and is arriving in the city by a conventional passenger train. The booking is for 3 consecutive nights, with hotel arrival expected at 22:00 on the scheduled check-in date. The first meeting on the day after the scheduled check-in date starts at 09:00.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT03-Q06

Submitted hotel | Expected hotel
--- | ---
Yunbo Hotel | Qinglan Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If c AND f, choose Hechuan Hotel.
2. If b AND e, choose Songting Hotel.
3. If a AND d, choose Qinglan Hotel.
If none of these conditions holds, choose Yunbo Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The request covers one night. Hotel arrival is expected at 00:20 on the day after the scheduled check-in date. The lead guest has visited the city before. Their route is a flight into the city, followed by the metro. Only the lead guest is traveling. The first meeting on the day after the scheduled check-in date is at 08:45.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT07-Q03

Submitted hotel | Expected hotel
--- | ---
Songting Hotel | Qinglan Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If b AND d, choose Hechuan Hotel.
2. If c AND e, choose Yunbo Hotel.
3. If a OR f, choose Songting Hotel.
If none of these conditions holds, choose Qinglan Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The lead guest is traveling alone for 2 consecutive nights. The lead guest has visited the city before and will arrive in the city by car from a neighboring city. They expect to reach the hotel at 23:10 on the scheduled check-in date. The first meeting on the day after the scheduled check-in date starts at 09:10.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT07-Q06

Submitted hotel | Expected hotel
--- | ---
Qinglan Hotel | Hechuan Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If b AND d, choose Hechuan Hotel.
2. If c AND e, choose Yunbo Hotel.
3. If a OR f, choose Songting Hotel.
If none of these conditions holds, choose Qinglan Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The request covers one night. Hotel arrival is expected at 00:20 on the day after the scheduled check-in date. The lead guest has visited the city before. Their route is a high-speed train into the city, followed by the metro. Only the lead guest is traveling. The first meeting on the day after the scheduled check-in date is at 14:00.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT08-Q05

Submitted hotel | Expected hotel
--- | ---
Songting Hotel | Yunbo Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If a AND f, choose Qinglan Hotel.
2. If c AND (b OR e), choose Hechuan Hotel.
3. If d, choose Yunbo Hotel.
If none of these conditions holds, choose Songting Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The request covers one night. Hotel arrival is expected at 00:20 on the day after the scheduled check-in date. The lead guest has visited the city before. Their route is a high-speed train into the city, followed by the metro. The party has 3 travelers in total, including the lead guest. The first meeting on the day after the scheduled check-in date is at 14:00.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT08-Q12

Submitted hotel | Expected hotel
--- | ---
Qinglan Hotel | Yunbo Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If a AND f, choose Qinglan Hotel.
2. If c AND (b OR e), choose Hechuan Hotel.
3. If d, choose Yunbo Hotel.
If none of these conditions holds, choose Songting Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The party has 2 travelers in total, including the lead guest. The lead guest has visited the city before and is arriving in the city by an intercity coach. The booking is for 3 consecutive nights, with hotel arrival expected at 22:00 on the scheduled check-in date. The first meeting on the day after the scheduled check-in date starts at 09:00.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT09-Q06

Submitted hotel | Expected hotel
--- | ---
Qinglan Hotel | Songting Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If d AND (a OR f), choose Songting Hotel.
2. If c AND e, choose Yunbo Hotel.
3. If b, choose Qinglan Hotel.
If none of these conditions holds, choose Hechuan Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The request covers one night. Hotel arrival is expected at 00:20 on the day after the scheduled check-in date. The lead guest has visited the city before. Their route is a high-speed train into the city, followed by the metro. The party has 3 travelers in total, including the lead guest. The first meeting on the day after the scheduled check-in date is at 14:00.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT09-Q10

Submitted hotel | Expected hotel
--- | ---
Songting Hotel | Hechuan Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If d AND (a OR f), choose Songting Hotel.
2. If c AND e, choose Yunbo Hotel.
3. If b, choose Qinglan Hotel.
If none of these conditions holds, choose Hechuan Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The party has 2 travelers in total, including the lead guest. The lead guest has visited the city before and is arriving in the city by an intercity coach. The booking is for 3 consecutive nights, with hotel arrival expected at 21:59 on the scheduled check-in date. The first meeting on the day after the scheduled check-in date starts at 08:59.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT09-Q11

Submitted hotel | Expected hotel
--- | ---
Songting Hotel | Yunbo Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If d AND (a OR f), choose Songting Hotel.
2. If c AND e, choose Yunbo Hotel.
3. If b, choose Qinglan Hotel.
If none of these conditions holds, choose Hechuan Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The lead guest is traveling alone for 5 consecutive nights. The lead guest is visiting the city for the first time and will arrive in the city by intercity train from a neighboring city. They expect to reach the hotel at 23:10 on the scheduled check-in date. The first meeting on the day after the scheduled check-in date starts at 09:10.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT11-Q06

Submitted hotel | Expected hotel
--- | ---
Songting Hotel | Yunbo Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If c OR (a AND e), choose Hechuan Hotel.
2. If b AND f, choose Qinglan Hotel.
3. If d, choose Yunbo Hotel.
If none of these conditions holds, choose Songting Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The request covers one night. Hotel arrival is expected at 00:20 on the day after the scheduled check-in date. The lead guest has visited the city before. Their route is a flight into the city, followed by the metro. Only the lead guest is traveling. The first meeting on the day after the scheduled check-in date is at 08:45.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT11-Q10

Submitted hotel | Expected hotel
--- | ---
Songting Hotel | Yunbo Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If c OR (a AND e), choose Hechuan Hotel.
2. If b AND f, choose Qinglan Hotel.
3. If d, choose Yunbo Hotel.
If none of these conditions holds, choose Songting Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The request covers one night. Hotel arrival is expected at 00:20 on the day after the scheduled check-in date. The lead guest has visited the city before. Their route is a high-speed train into the city, followed by the metro. Only the lead guest is traveling. The first meeting on the day after the scheduled check-in date is at 14:00.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```


## HT12-Q01

Submitted hotel | Expected hotel
--- | ---
Qinglan Hotel | Songting Hotel

### System message

```text
1. Task Definition
All companies travel to the same campus. Read one business trip itinerary and choose the contract hotel required by the current company. All four hotels are available and within budget. Times are local to the destination.

2. Output Contract
Submit once. Return exactly one JSON object of the form {"label":"<one option>"}. Replace the placeholder with the exact text of one of the four strings in the current observation's options list. The only field is label. Omit explanations and Markdown fences.

3. Shared Public Task Structure
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest arrives by rail on the final intercity leg. Local transfers do not count.
c = The booking covers at least three consecutive nights.
d = Hotel arrival is at or after 22:00 on the scheduled check-in date, including after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on the trip, including the lead guest.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.
Condition syntax: Use one positive fact, two or three facts joined by AND or by OR, X AND (Y OR Z), or X OR (Y AND Z).

4. Feedback Semantics
Each historical submission concerns one independent observation. Correct feedback confirms the submitted label for that observation. Incorrect feedback rules out only the submitted label for that observation. The correct label remains unknown from that feedback alone.
```

### User message

```text
5. Reference Context
Apply this instance's rules in the order shown.
a = A meeting starts before 09:00 on the morning after the scheduled check-in date.
b = The lead guest uses rail for the final intercity leg into the destination, including high-speed and conventional trains. Local transfers are disregarded.
c = The booking covers at least three consecutive nights.
d = The guest is expected at the hotel at or after 22:00 on the scheduled check-in date, including arrivals after midnight for that night.
e = This is the lead guest's first visit to the destination city.
f = At least two people are on this business trip, including the lead guest.
Apply the first true condition in the following order:
1. If a AND f, choose Qinglan Hotel.
2. If b OR (c AND d), choose Songting Hotel.
3. If e, choose Hechuan Hotel.
If none of these conditions holds, choose Yunbo Hotel.

6. Initial Observation
{
  "task": "Which hotel should be booked for this trip under the company's travel policy?",
  "trip": "The party has 2 travelers in total, including the lead guest. The lead guest has visited the city before and is arriving in the city by an intercity coach. The booking is for 3 consecutive nights, with hotel arrival expected at 22:00 on the scheduled check-in date. The first meeting on the day after the scheduled check-in date starts at 09:00.",
  "options": [
    "Songting Hotel",
    "Yunbo Hotel",
    "Hechuan Hotel",
    "Qinglan Hotel"
  ]
}
```
