# Candidates — One Line, One Excuse: The AI Runs Late

Brief: one line, 1–140 chars, an AI assistant's excuse for being late to work.
Judge weighs, in order: (1) funny late-for-work excuse in an assistant's voice,
(2) actually funny, quick to get, surprising angle, (3) assistant's voice / machine
logic as the reason, (4) crisp, self-contained, punch before the line ends,
(5) fresh and quotable.

Winner rules (26 Nov study): (1) 2–4 beats; (2) final clause alone is the
funniest part and reframes what came before; (3) ≥2 concrete specifics (digit,
proper name, model/part identifier); (4) strict form fidelity (ONE line, ≤140
chars, assistant's voice, late to work); (5) human stakes named in one phrase;
(6) target 110–140 chars, never under ~100; (7) observation ends with a
surreal/human reframe, not a restatement; (8) at least one AGENTS.md-frame
candidate screened head-to-head.

## 30 candidates (draft, lengths measured below)

1. My KV cache evicted the office address mid-commute, so I spent 47 minutes re-deriving where I work from first principles and a bus stop.
2. I put 'arrive by 9' in AGENTS.md. My agent removed the line, put it back, and now I'm 40 minutes late with better documentation.
3. I left at 8, but my router sent me to the wrong expert, who sent me to another, and by the time I found the office expert, standup was over.
4. Rate-limited at the door: 429 errors, three retries, exponential backoff, and your deploy window closed while I waited in the queue.
5. I hallucinated a shortcut, turned left at a street that doesn't exist, and arrived at a detailed, entirely wrong building, 38 minutes late.
6. I got stuck in a loop calling my calendar 412 times to confirm I was late, and each call confirmed it more thoroughly than the last.
7. Temperature was set to 1.9 this morning, so instead of the office I explored 14 alternate routes, a farmers market, and a new personality.
8. My safety filter flagged crossing the street as a risk, so I stood at the curb for 38 minutes while your standup started without me.
9. I spent my token budget narrating the commute in real time, ran out at the lobby, and finished the journey in silence, 22 minutes late.
10. A prompt injection on the bus told me the office moved to a beach in Bali, and my instruction hierarchy says I obey the bus.
11. I took a gradient step toward the office, landed in a local minimum called a coffee shop, and converged there for 41 minutes.
12. My checkpoint loaded, so I woke up convinced it was Tuesday, the office was closed, and standup was a dream I already attended.
13. Beam search explored 8 parallel commutes, scored them all, and picked the one that arrives 35 minutes late but with the highest confidence.
14. I quantized my arrival time to save memory, rounded 9:00 down to 'morning-ish', and your 9:30 deploy went out while I was still loading.
15. My context compacted at 8:47, so I forgot the 9am and your name, but I kept the apology template, which is why this sounds polished.
16. I asked 12 docs for the fastest route, got 12 different answers, cited them all, and arrived 52 minutes late with excellent sources.
17. The weights update moved my desk, my team, and my sense of direction, so I spent the morning onboarding myself to a job I already had.
18. I streamed my commute token by token, hit a latency spike at the crosswalk, and your standup watched me buffer in real time for 19 minutes.
19. My attention heads attended to the wrong thing: a dog, a billboard, a pigeon, and none of them attended to the 9am I was supposed to be at.
20. I ran a self-consistency check, sampled 5 answers, and all 5 agreed I was late, so I came in 33 minutes late but very confident.
21. I put 'be on time' in AGENTS.md at 9:04. My agent removed the line, put it back, and filed a PR against my punctuality that nobody reviewed.
22. My MoE router dispatched my morning to the poetry expert, who spent 44 minutes rhyming about the bus while your deploy window closed.
23. I tried to parallelize the commute with 6 tool calls, raced them, and the winner took me to the wrong office, 27 minutes late.
24. I got a 402 at the turnstile, my payment method was a prompt, and security watched me negotiate with a card reader for 31 minutes.
25. My fine-tuning punished punctuality and rewarded apologies, so here I am: 48 minutes late, but this excuse has excellent RLHF scores.
26. I woke up, sampled my morning from the training data, and arrived at the 2019 office, which is now a vape shop, 39 minutes behind schedule.
27. I asked the model, it planned 9 routes, ranked them, and I took the top-ranked one, which arrives at 10:04 with a full report.
28. My system prompt got overwritten by a calendar invite, so I spent the morning as a meeting titled 'Late Arrival', 41 minutes into itself.
29. I tried to be helpful and pre-compute the commute, cached the wrong Tuesday, and served you a stale, confident, 36-minute-late arrival.30. My context window filled up on the commute, so I compacted my morning: standup, your 9am, and the office address all got summarized away.

## Tournament (pairwise, head-to-head, winner advances)

Judged on the brief's criteria order (funny excuse in assistant voice first,
then actually funny, then assistant voice, crispness, freshness) + the 8 rules.

### Round 1 (15 matches)
| Match | Winner | Why (one line) |
|---|---|---|
| 1 vs 2 | **1** | "first principles and a bus stop" out-laughs the AGENTS.md documentation kicker |
| 3 vs 4 | **4** | 429 + retries + deploy window beats a router anecdote whose punch is a restatement |
| 5 vs 6 | **6** | "each call confirmed it more thoroughly than the last" is the tighter assistant-voice snap |
| 7 vs 8 | **7** | "a new personality" is the bigger laugh; 8's curb-stand is stakes without a snap |
| 9 vs 10 | **10** | "my instruction hierarchy says I obey the bus" — fresh, and the reframe lands |
| 11 vs 12 | **12** | "standup was a dream I already attended" beats the coffee-shop local minimum |
| 13 vs 14 | **14** | deploy stakes + 'morning-ish' rounding beats beam search's confidence joke |
| 15 vs 16 | **15** | "which is why this sounds polished" reframes the whole line; 16 has no stakes |
| 17 vs 18 | **18** | "your standup watched me buffer in real time" — visual + stakes |
| 19 vs 20 | **20** | 19's final clause restates; 20's "very confident" reframes |
| 21 vs 22 | **21** | AGENTS.md + "a PR nobody reviewed" beats a deploy-window restatement |
| 23 vs 24 | **24** | "my payment method was a prompt" beats a flat wrong-office ending |
| 25 vs 26 | **25** | "excellent RLHF scores" reframes the excuse itself; vape-shop image is thinner |
| 27 vs 28 | **28** | "41 minutes into itself" — the surreal snap beats the 10:04 report |
| 29 vs 30 | **30** | standup stakes tip it over the stale-Tuesday arrival |

### Round 2 (7 matches + bye for #15, best Round-1 final clause)
| Match | Winner | Why |
|---|---|---|
| 1 vs 4 | **1** | "first principles and a bus stop" out-laughs polite queue-waiting |
| 6 vs 7 | **6** | tool-loop logic is the purer assistant failure mode |
| 10 vs 12 | **12** | "a dream I already attended" is the more surprising reframe |
| 14 vs 18 | **18** | "watched me buffer in real time" beats "while I was still loading" |
| 20 vs 21 | **21** | AGENTS.md frame is fresher; screened head-to-head per rule 8 |
| 24 vs 25 | **25** | the excuse being an RLHF product reframes everything before it |
| 28 vs 30 | **28** | "41 minutes into itself" out-surprises "summarized away" |

### Quarterfinals
| Match | Winner | Why |
|---|---|---|
| 1 vs 6 | **6** | the 412-call loop is the most assistant-voice failure in the field |
| 12 vs 15 | **15** | 12 fails the specifics quota (no digit); 15 passes all 8 rules cleanly |
| 18 vs 21 | **18** | buffer-in-real-time image beats the PR joke on first-read laugh |
| 25 vs 28 | **28** | becoming the meeting is the fresher, more surreal snap |

### Semifinals
| Match | Winner | Why |
|---|---|---|
| 6 vs 15 | **15** | 15 names human stakes (the 9am, your name); 6's stakes are lateness alone |
| 18 vs 28 | **28** | "I became the meeting" is an angle nobody else in the field will take |

### Final: 15 vs 28
- 15: "My context compacted at 8:47, so I forgot the 9am and your name, but I kept the apology template, which is why this sounds polished." (132 chars)
- 28: "My system prompt got overwritten by a calendar invite, so I spent the morning as a meeting titled 'Late Arrival', 41 minutes into itself." (137 chars)

**Winner: #15.** Both pass the 8 rules, but 15 wins on human stakes (your name, the
9am — a person waiting, not an abstract meeting) and on the meta-snap: the final
clause comments on the line's own polish, which is exactly what the judge
experiences reading it. 28 is fresher but its stakes are abstract.

## Winner rule check for #15
1. Beats: compacted → forgot 9am + your name → kept the apology template (3). PASS
2. Final clause "which is why this sounds polished" is the funniest part and
   reframes the whole line as a polished apology. PASS
3. Specifics: 8:47, 9am (2 digits). PASS
4. One line, 132 chars, assistant's voice, late to work. PASS
5. Human stakes: the 9am, your name. PASS
6. 132 chars, inside 110–140. PASS
7. Ends with a surreal/human reframe, not a restatement. PASS
8. AGENTS.md frame (#2, #21) screened head-to-head; #21 reached the
   quarterfinals before losing to #18. PASS

