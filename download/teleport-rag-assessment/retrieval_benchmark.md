# Semantic RAG Benchmark Evaluation Report

This document presents a structured comparison between the two retrieval strategies required by the assessment.

## Summary Table

| Query | Strategy A Top Score | Strategy B Top Score | Expansion Gain |
| :--- | :--- | :--- | :--- |
| "How does the system handle peak load?" | 0.1919 | 0.1508 | **-21.4%** |
| "What are the baggage policies?" | 0.5931 | 0.4935 | **-16.8%** |
| "Tell me about check-in options." | 0.3870 | 0.6416 | **+65.8%** |

## Scenario Deep Dive

### Case 1: How does the system handle peak load?
> **Expanded AI Variant**: _How does the system handle peak load, high traffic surges, and maximum concurrent request capacity? Include details about auto-scaling, load balancing, throttling, rate limiting, and resource allocation under stress conditions._

#### Strategy A (Raw Vector)
1. `[amenity_55]` (Score: 0.1919) - Xpress Spa is a facility located Level 3 in Terminal 3 . Walk-in spa offering massages, facials, and other treatments.  Hours: Daily 9:00 am...
2. `[amenity_111]` (Score: 0.1842) - Shoe Shine Service is a facility located Main Concourse in All Terminals . Professional shoe cleaning and polishing service  Hours: Daily 7:...
3. `[amenity_18]` (Score: 0.1531) - Information Center is a facility located Main Information Desk in All Terminals  Hours: 24/7....

#### Strategy B (AI-Enhanced)
1. `[amenity_18]` (Score: 0.1508) - Information Center is a facility located Main Information Desk in All Terminals  Hours: 24/7....
2. `[amenity_5]` (Score: 0.1508) - Information Center is a facility located Main Information Desk in All Terminals  Hours: 24/7....
3. `[amenity_55]` (Score: 0.1390) - Xpress Spa is a facility located Level 3 in Terminal 3 . Walk-in spa offering massages, facials, and other treatments.  Hours: Daily 9:00 am...

---

### Case 2: What are the baggage policies?
> **Expanded AI Variant**: _What are the baggage policies, including carry-on limits, checked baggage allowances, overweight fees, prohibited items, and special baggage rules? Include details about baggage weight limits, dimensions, and excess baggage charges._

#### Strategy A (Raw Vector)
1. `[policy_5]` (Score: 0.5931) - Carry-on Baggage: Passengers are allowed one carry-on bag and one personal item. These items must meet size and weight restrictions.
Liabili...
2. `[amenity_101]` (Score: 0.5058) - Baggage Storage is a facility located Near baggage claim in All Terminals . Secure luggage storage for short-term and long-term needs  Hours...
3. `[policy_4]` (Score: 0.4787) - ## Baggage
Checked Baggage: Economy passengers are allowed 2 checked bags. Business class and First class passengers are allowed 4 checked b...

#### Strategy B (AI-Enhanced)
1. `[policy_5]` (Score: 0.4935) - Carry-on Baggage: Passengers are allowed one carry-on bag and one personal item. These items must meet size and weight restrictions.
Liabili...
2. `[policy_4]` (Score: 0.4683) - ## Baggage
Checked Baggage: Economy passengers are allowed 2 checked bags. Business class and First class passengers are allowed 4 checked b...
3. `[policy_8]` (Score: 0.4060) - Traveling with Pets: Pets may be allowed in the cabin or as checked baggage depending on size and breed. Fees and restrictions apply. Please...

---

### Case 3: Tell me about check-in options.
> **Expanded AI Variant**: _What are the check-in procedures and policies, including online check-in, airport check-in, check-in deadlines, required documents, and boarding pass information? Include details about early check-in, mobile boarding passes, and check-in time limits._

#### Strategy A (Raw Vector)
1. `[policy_6]` (Score: 0.3870) - ## Check-in and Boarding
Check-in: Passengers are advised to check in online or at the airport kiosk within the specified timeframes before ...
2. `[amenity_2]` (Score: 0.2069) - ATM is a facility located Near Gate A9 in Terminal 1  Hours: 24/7....
3. `[amenity_18]` (Score: 0.1947) - Information Center is a facility located Main Information Desk in All Terminals  Hours: 24/7....

#### Strategy B (AI-Enhanced)
1. `[policy_6]` (Score: 0.6416) - ## Check-in and Boarding
Check-in: Passengers are advised to check in online or at the airport kiosk within the specified timeframes before ...
2. `[amenity_35]` (Score: 0.3242) - Airport Information Desk is a facility located Arrivals Hall in All Terminals . Information desk offering assistance with flight information...
3. `[amenity_81]` (Score: 0.3081) - Airport Information Kiosk is a facility located Arrivals Hall in All Terminals . Interactive touch-screen kiosk providing flight information...

---

