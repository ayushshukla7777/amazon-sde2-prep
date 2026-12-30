# What Amazon SDE II (L5) actually asks — India loop, 2026

_Sources: ~10 public 2026 interview reports (Bengaluru/Hyderabad) + Amazon's own prep pages. Teams differ —
treat this as a field report, not a rulebook._

## 1. The funnel

```
Apply (Amazon.jobs / LinkedIn / referral)
   ↓ ~5 days
Online Assessment  (~2 h)
   ↓ ~4 days → recruiter call → ASK FOR ONE WEEK TO PREPARE
   ↓ (some candidates: one 45-min phone screen)
Loop — 4 interviews × 60 min (often all within 5 days; sometimes one in-person day)
   ├─ R1  DSA + Leadership Principles
   ├─ R2  Low-level design + LP
   ├─ R3  High-level design + LP
   └─ R4  Bar Raiser (project deep-dive, sometimes a DSA)
   ↓ ~3 days
Verdict / offer
```

Real 2026 example: applied → OA in 5 days → recruiter called 4 days later → asked for a week →
4 rounds done in 5 days → verdict 3 days later. **Recruiters almost always grant a week.** Use it.

Comp anchor (levels.fyi, Dec 2026): **SDE II / L5 in India ≈ ₹63 LPA median total comp.**

---

## 2. Round by round — what it is really scoring

### Online Assessment (~2 h)
- **2 coding problems** (LeetCode medium; typical: Longest Consecutive Sequence, Remove Duplicates from
  Sorted Array II, Ones and Zeroes-style subset DP, Jump Game VI in disguise, lexicographically largest
  sequence after sorting a window of size K, Maximum Coins from K Consecutive Bags LC 3413) **with a real compiler**.
- **Work simulation** (~15 min) + **two work-style surveys**. They are scored against the Leadership
  Principles. Answer as yourself and consistently — trying to "say what they want" makes your profile inconsistent.
- **2026 variants**: one coding problem replaced by an **AI-assisted debugging task** (failing tests + an AI
  helper) or a **repository task** (fix moderation/rate-limiting in an existing API without breaking
  behaviour). Have your testing/reading-an-unfamiliar-repo muscle ready.

### DSA round (60 min, + LPs)
A typical 2026 DSA round is **1–2 medium problems, occasionally a hard** (reported: LCA in a binary tree,
Course Schedule with a "batch of courses only if valid" variant, ad server with priorities/show-limits/cooldowns,
Search in Rotated Sorted Array). What is scored:
1. **Clarify before coding** — inputs, constraints, edge cases (empty, 1 element, duplicates, overflow, size 10^9).
2. **Think out loud** — state the brute force, the observation that beats it, then complexity.
3. **Write runnable, syntactically correct code in the editor** — not pseudocode. Plain editor, no compiler in some rounds.
4. **Dry-run the code on a small example** — several 2026 reports say interviewers cared about the dry run as much as the final complexity.
5. **Test**: name the edge cases and walk them.
6. **Complexity**: time and space, for your solution and the one you improved on.
   Then 15–30 min of LPs, usually at the start.

### Low-level design round (60 min, + LPs)
Model a small system **in classes**, explain how it extends, and often write some code.
Reported 2026 LLD questions:
- **Return/refund resolution system** — returns & refunds today, gift cards later, rules varying by category and marketplace
- **BookMyShow-style ticket booking** (design discussion, no code)
- **Linux `find` command API** (Hiring Manager round — design the API, not the regex)
- Wallet, Splitwise, rate limiter, parking lot (already in `~/notes/lld` — reusable)
> **The extensibility follow-up is the real question.** Reach for a strategy / rules interface early so
> "now add gift cards" is one new class, not a rewrite. Say your extension points out loud.

### High-level design round (60 min, + LPs)
A system at scale: API, data model, storage choice, caching, fan-out, failure handling. Reported 2026 HLD questions:
- **News feed** with the celebrity fan-out problem
- **Music streaming** with search and recommendations
- **Online multiplayer Battleship** with ranked matchmaking and multi-region play
- **Stock-broker style order system**
- **AWS price estimation** system with corporate discounts
How to run the 45 min: **constraints first** (QPS, data size, read/write ratio, latency) → say assumptions aloud
→ API → data model → box diagram → storage choice → cache → fan-out → failure/skew → trade-off summary.
Interviewer follow-ups are hints about what they want covered — answer the hint, not the last sentence.

### Bar Raiser round (60 min, + LPs)
An interviewer from outside the team with veto power; you usually don't know who it is.
**Often a project deep-dive**: your architecture, trade-offs, what *you* personally built, and measured impact
(numbers). Can end with a short DSA (Search in Rotated Sorted Array appeared in the last 10 minutes).
**Prepare one project you can go three levels deep on**: what you built, what you'd change now, the numbers, the disagreement
you handled.

---

## 3. The Leadership Principles (16, as listed Nov 2026)

Every round has LP questions — **2–3 per interviewer, 10–30 min of each round**, always at least one.
Principles named in the 2026 reports, with frequency: **Learn and Be Curious (3), Ownership (3),
Customer Obsession (3), Dive Deep (2), Deliver Results (2), Have Backbone; Disagree and Commit (2),
Earn Trust (1)**. Every round had ≥1 LP question.

| # | Principle | What the question sounds like | Story type to bring |
|---|---|---|---|
| 1 | Customer Obsession | "Tell me about a time you went beyond what was asked for a customer/user" | shipped something users needed vs. what was asked |
| 2 | Ownership | "A time you took responsibility beyond your role" | fix-anything, end-to-end |
| 3 | Invent and Simplify | "A time you made something much simpler / cheaper" | simplification, tooling |
| 4 | Are Right, A Lot | "A time you made a judgement call on incomplete data" | decision + evidence + what happened |
| 5 | Learn and Be Curious | "Something you learned without being asked" | self-taught skill that paid off |
| 6 | Hire and Develop the Best | "A time you helped someone get better" | mentoring, review quality |
| 7 | Insist on the Highest Standards | "A time you refused to accept a mediocre result" | raising the bar, defect |
| 8 | Think Big | "A time you proposed a bigger solution than expected" | scope expansion with a plan |
| 9 | Bias for Action | "A time you acted before you were certain" | ship-then-fix, reversible decision |
| 10 | Frugality | "A time you did more with less" | budget/constraint story |
| 11 | Earn Trust | "A time you gave/received hard feedback" | honesty, credibility |
| 12 | Dive Deep | "A time you traced a problem to its root cause" | debugging war story |
| 13 | Have Backbone; Disagree and Commit | "A time you disagreed with your manager/team and then committed" | conflict + resolution |
| 14 | Deliver Results | "A time you delivered despite obstacles" | deadline, death-march |
| 15 | Strive to be Earth's Best Employer | "A time you improved how the team worked" | team/process improvement |
| 16 | Success and Scale Bring Broad Scope | "A time you considered the wider impact of a decision" | downstream effects, ethics |

**Story bank target: 8–10 stories**, each covering 2–3 LPs. Write them in week 1 (see `02-lp-stories.md`).
They will also ask: "Tell me about yourself" (60–90 s), "Why Amazon?", "A time you failed" (hard requirement —
every candidate gets a failure question), "A disagreement", "A time you got it wrong".
**Some 2026 loops added a GenAI question to the behavioural section** — have a short honest answer about how you
use AI tools day to day and where you verify them.

---

## 4. How candidates get rejected (from the same reports)

- Solving in near-silence; saying the complexity only at the end (or never).
- Pseudocode / code that wouldn't compile; not walking the edge cases.
- Not dry-running on an example.
- HLD: jumping to a diagram without constraints; no storage choice or no failure plan; no trade-offs named.
- LLD: no extension point; the follow-up ("now add gift cards") forces a rewrite.
- LP: stories that are "we" not "I"; no numbers; no conflict; can't answer a follow-up "what did *you* do, and what happened?"
- Inconsistent work-style survey in the OA (trying to guess the "right" answer).
- Not asking the recruiter for another week when you needed it (they usually say yes).

## 5. Questions to ask them (have 2–3 ready)

Pick from: *"How does this team measure success for this role at 6 months?" · "What's the most common
reason things go slower than they should here?" · "How do you split ownership between this team and the
adjacent teams?" · "What does growth from SDE II to SDE III look like on this team?" · "How does the team
use the Operations/on-call rotation?"*
