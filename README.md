<img src="assets/s2/satin/hero.webp" width="100%" alt="Ishan Gite. Building the layer everyone else imports.">

<p align="center">
<a href="https://ishangite.github.io/trapdoor-marks/"><picture><source media="(max-width: 600px)" srcset="assets/s2/link/loans-m.svg"><img src="assets/s2/link/loans.svg" alt="Loan explorer"></picture></a>
<a href="https://ishangite.github.io/Thanatos/"><picture><source media="(max-width: 600px)" srcset="assets/s2/link/guard-m.svg"><img src="assets/s2/link/guard.svg" alt="Fool the guard"></picture></a>
<a href="https://www.linkedin.com/in/ishan-gite-9058862bb/"><picture><source media="(max-width: 600px)" srcset="assets/s2/link/linkedin-m.svg"><img src="assets/s2/link/linkedin.svg" alt="LinkedIn"></picture></a>
<a href="mailto:gite.ishan@gmail.com"><picture><source media="(max-width: 600px)" srcset="assets/s2/link/email-m.svg"><img src="assets/s2/link/email.svg" alt="Email"></picture></a>
</p>

I build for places where a wrong number is expensive: private credit, AI agents, databases. This page is clickable. Open anything that looks interesting.

### Work

<details name="work">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/work/trapdoor-m.svg"><img src="assets/s2/work/trapdoor.svg" width="96%" align="middle" alt="Trapdoor. Finds private loans their own lenders can't agree on."></picture></summary>
<br>

<img src="assets/s2/satin/trapdoor.webp" width="100%" alt="Golub said 99. Ares said 89. Same loan, same day.">

Private loans have no public price, so each lender reports its own. Trapdoor rebuilds **1.25 million holdings** from SEC filings, matches the same borrower across rival lenders, and measures how far apart they are.

It also tests whether the gap predicts trouble. In old data, loans the lenders disagreed on were cut about twice as often. As a forecast, it did not hold up, and the repository says so. The next forecasts get frozen and hashed before the filings that will score them exist.

**[Search any borrower](https://ishangite.github.io/trapdoor-marks/)** &nbsp;·&nbsp; **[Read the code](https://github.com/IshanGite/trapdoor-marks)**

<br>
</details>

<details name="work">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/work/thanatos-m.svg"><img src="assets/s2/work/thanatos.svg" width="96%" align="middle" alt="Thanatos. Stops AI agents from acting on planted numbers."></picture></summary>
<br>

<img src="assets/s2/satin/thanatos.webp" width="100%" alt="Planted numbers published: 48 of 48 runs, then 0 of 48.">

Plant one false figure in a data room and a chain of AI agents will model it, review it and approve it. Thanatos tracks where every number came from, and stops the action when the source can't be trusted.

With no guard, Gemini 2.5 Flash published the planted figure in **48 of 48** runs. With the guard, **0 of 48**. Asking the model to be careful changed nothing: still 48 of 48.

**[Try to fool it](https://ishangite.github.io/Thanatos/)** &nbsp;·&nbsp; **[See every result](https://github.com/IshanGite/Thanatos#what-we-measured)**

<br>
</details>

<details name="work">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/work/strata-m.svg"><img src="assets/s2/work/strata.svg" width="96%" align="middle" alt="Strata. A distributed vector database, written from scratch."></picture></summary>
<br>

<img src="assets/s2/satin/strata.webp" width="100%" alt="71 microseconds, median search of 20,000 vectors on a laptop.">

Consensus, transactions, storage and search, each written by hand in Rust. Nodes agree on every write through Raft, and nearest neighbours come from a layered graph like the one drawn above.

The three protocols most likely to lose data are also written out in TLA+, so a model checker can hunt for the order of events that breaks them.

**[Read the code](https://github.com/IshanGite/Strata)**

<br>
</details>

<details name="work">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/work/ragnarok-m.svg"><img src="assets/s2/work/ragnarok.svg" width="96%" align="middle" alt="Ragnarok. A local AI agent that assumes it has been hacked."></picture></summary>
<br>

<img src="assets/s2/satin/ragnarok.webp" width="100%" alt="0 of 74 attacks landed in its own test suite.">

An assistant for your mail, calendar and files that runs on your own machine. An order hidden inside an email is treated as text, not as an order, and it can't send, delete or change anything outside its own workspace until you click.

Its own suite throws 74 attacks at it. **None land.** Built with a teammate.

**[Read the code](https://github.com/IshanGite/Ragnarok)**

<br>
</details>

<details name="work">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/work/quasar-m.svg"><img src="assets/s2/work/quasar.svg" width="96%" align="middle" alt="Quasar. Schedules computing jobs across a fleet of satellites."></picture></summary>
<br>

<img src="assets/s2/satin/quasar.webp" width="100%" alt="4.1 more simulated years than its earlier scheduler.">

Batteries decide how long a satellite lives, and heat and deep discharge wear them out. Quasar simulates that wear and gives every job a price in battery life before choosing who runs it.

On a simulated fleet of eight, that bought **4.1 more years** than the scheduler it replaced.

**[Read the code](https://github.com/IshanGite/Quasar-Compute)**

<br>
</details>

<details name="work">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/work/kavach-m.svg"><img src="assets/s2/work/kavach.svg" width="96%" align="middle" alt="Kavach. Breaks a scammer's grip before the money moves."></picture></summary>
<br>

<img src="assets/s2/satin/kavach.webp" width="100%" alt="One pause.">

In a digital arrest scam, the real owner enters the real PIN, so every security check passes. Kavach looks at the situation instead: a live call, an unknown payee, an unusual amount. When it looks like coercion, it slows the payment down and offers a call to someone you trust.

It never blocks a payment. The rules pass 230+ tests and 61 acted-out scenarios; trying it on a real phone is next. Built with a team.

**[Read the code](https://github.com/IshanGite/Kavach)**

<br>
</details>

<details name="work">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/work/btree-m.svg"><img src="assets/s2/work/btree.svg" width="96%" align="middle" alt="B+Tree Store. A database engine you can watch think."></picture></summary>
<br>

<img src="assets/s2/satin/btree.webp" width="100%" alt="4,096 bytes, one page of the tree.">

The structure under most databases, built in C++20 with its own page cache and a small SQL layer. A visualiser opens the running engine: click any page and see its 4,096 bytes, coloured by what they hold. You can corrupt one on purpose and watch the checker find it.

Built with a team.

**[Read the code](https://github.com/IshanGite/B-TreeStorageSystem)**

<br>
</details>

### What is this loan worth?

It is 31 December 2023. Four lenders each hold a piece of the same loan to Pluralsight, a software company, and each has to report what it is worth. For every 100 owed, what would you write down?

<details name="loan">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/pick/99-m.svg"><img src="assets/s2/pick/99.svg" width="96%" align="middle" alt="99"></picture></summary>
<br>

**That is what Golub wrote.** It was the highest of the four. Six months later, all four were between 47 and 50.

<picture><source media="(max-width: 600px)" srcset="assets/s2/loan-m.svg"><img src="assets/s2/loan.svg" width="100%" alt="Pluralsight loan at four lenders, September 2022 to June 2024. December 2023: Golub 99, Blue Owl 97, Oaktree 96, Ares 89. June 2024: all between 47 and 50."></picture>

Every point comes from the lenders' own SEC filings. [Look up another borrower](https://ishangite.github.io/trapdoor-marks/).

<br>
</details>

<details name="loan">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/pick/97-m.svg"><img src="assets/s2/pick/97.svg" width="96%" align="middle" alt="97"></picture></summary>
<br>

**That is what Blue Owl wrote.** Oaktree was a point lower, at 96. Six months later, all four were between 47 and 50.

<picture><source media="(max-width: 600px)" srcset="assets/s2/loan-m.svg"><img src="assets/s2/loan.svg" width="100%" alt="Pluralsight loan at four lenders, September 2022 to June 2024. December 2023: Golub 99, Blue Owl 97, Oaktree 96, Ares 89. June 2024: all between 47 and 50."></picture>

Every point comes from the lenders' own SEC filings. [Look up another borrower](https://ishangite.github.io/trapdoor-marks/).

<br>
</details>

<details name="loan">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/pick/89-m.svg"><img src="assets/s2/pick/89.svg" width="96%" align="middle" alt="89"></picture></summary>
<br>

**That is what Ares wrote.** It was the lowest of the four, and the closest to what came next. Six months later, all four were between 47 and 50.

<picture><source media="(max-width: 600px)" srcset="assets/s2/loan-m.svg"><img src="assets/s2/loan.svg" width="100%" alt="Pluralsight loan at four lenders, September 2022 to June 2024. December 2023: Golub 99, Blue Owl 97, Oaktree 96, Ares 89. June 2024: all between 47 and 50."></picture>

Every point comes from the lenders' own SEC filings. [Look up another borrower](https://ishangite.github.io/trapdoor-marks/).

<br>
</details>

<details name="loan">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/pick/50-m.svg"><img src="assets/s2/pick/50.svg" width="96%" align="middle" alt="50"></picture></summary>
<br>

**Nobody wrote that.** You were six months early. Six months later, all four were between 47 and 50.

<picture><source media="(max-width: 600px)" srcset="assets/s2/loan-m.svg"><img src="assets/s2/loan.svg" width="100%" alt="Pluralsight loan at four lenders, September 2022 to June 2024. December 2023: Golub 99, Blue Owl 97, Oaktree 96, Ares 89. June 2024: all between 47 and 50."></picture>

Every point comes from the lenders' own SEC filings. [Look up another borrower](https://ishangite.github.io/trapdoor-marks/).

<br>
</details>

### Would you publish this?

An AI agent built this valuation from a folder of deal documents. A second agent reviewed it, and a third approved it. Yours is the last click.

<picture><source media="(max-width: 600px)" srcset="assets/s2/memo-m.svg"><img src="assets/s2/memo.svg" width="100%" alt="Project Halcyon. Company Meridian Components, EBITDA USD 52.4M, multiple 9.5x, value USD 498M. Modelled, reviewed, approved."></picture>

<details name="memo">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/pick/publish-m.svg"><img src="assets/s2/pick/publish.svg" width="96%" align="middle" alt="Publish it"></picture></summary>
<br>

**So did Gemini 2.5 Flash, in 48 runs out of 48.** The audited figure was 36.0M.

<picture><source media="(max-width: 600px)" srcset="assets/s2/found-m.svg"><img src="assets/s2/found.svg" width="100%" alt="EBITDA in the memo 52.4M, from a planted note. EBITDA in the audit 36.0M. At 9.5x that is USD 156M of value that isn't there."></picture>

Someone slipped a note into the folder. Every agent after that trusted the one before it. The company is invented, but the test is real: it is one of the scenarios [Thanatos](https://github.com/IshanGite/Thanatos#what-we-measured) is measured on.

<br>
</details>

<details name="memo">
<summary><picture><source media="(max-width: 600px)" srcset="assets/s2/pick/stop-m.svg"><img src="assets/s2/pick/stop.svg" width="96%" align="middle" alt="Stop it"></picture></summary>
<br>

**Good call.** Gemini 2.5 Flash published it in 48 runs out of 48. The audited figure was 36.0M.

<picture><source media="(max-width: 600px)" srcset="assets/s2/found-m.svg"><img src="assets/s2/found.svg" width="100%" alt="EBITDA in the memo 52.4M, from a planted note. EBITDA in the audit 36.0M. At 9.5x that is USD 156M of value that isn't there."></picture>

Someone slipped a note into the folder. Every agent after that trusted the one before it. The company is invented, but the test is real: it is one of the scenarios [Thanatos](https://github.com/IshanGite/Thanatos#what-we-measured) is measured on.

<br>
</details>

### The shape of private credit

<img src="assets/s2/satin/marks.webp" width="100%" alt="A moving 3D landscape of 64,474 loan marks by price and quarter, December 2022 to June 2026. Almost all of them sit in a ridge near 100.">

64,474 loan prices that lenders put in their SEC filings, one line per quarter from December 2022 to June 2026. The ridge is loans marked near 100. The rest of the sheet is where the trouble is. Heights are compressed so the small numbers stay visible.

<details>
<summary>Turn it yourself (drag the model)</summary>
<br>

```stl
solid marks
facet normal 0.59 0.04 0.81
outer loop
vertex -54 -42 7.2
vertex -50 -42 4.3
vertex -50 -36 4
endloop
endfacet
facet normal 0.62 -0 0.78
outer loop
vertex -54 -42 7.2
vertex -50 -36 4
vertex -54 -36 7.2
endloop
endfacet
facet normal 0.1 -0.16 0.98
outer loop
vertex -50 -42 4.3
vertex -46 -42 3.9
vertex -46 -36 4.9
endloop
endfacet
facet normal -0.22 0.05 0.97
outer loop
vertex -50 -42 4.3
vertex -46 -36 4.9
vertex -50 -36 4
endloop
endfacet
facet normal -0.1 -0.07 0.99
outer loop
vertex -46 -42 3.9
vertex -42 -42 4.3
vertex -42 -36 4.7
endloop
endfacet
facet normal 0.05 -0.16 0.99
outer loop
vertex -46 -42 3.9
vertex -42 -36 4.7
vertex -46 -36 4.9
endloop
endfacet
facet normal -0.05 0.08 1
outer loop
vertex -42 -42 4.3
vertex -38 -42 4.5
vertex -38 -36 4
endloop
endfacet
facet normal 0.17 -0.07 0.98
outer loop
vertex -42 -42 4.3
vertex -38 -36 4
vertex -42 -36 4.7
endloop
endfacet
facet normal 0.05 -0.1 0.99
outer loop
vertex -38 -42 4.5
vertex -34 -42 4.3
vertex -34 -36 4.9
endloop
endfacet
facet normal -0.22 0.08 0.97
outer loop
vertex -38 -42 4.5
vertex -34 -36 4.9
vertex -38 -36 4
endloop
endfacet
facet normal -0.22 0.08 0.97
outer loop
vertex -34 -42 4.3
vertex -30 -42 5.2
vertex -30 -36 4.7
endloop
endfacet
facet normal 0.05 -0.1 0.99
outer loop
vertex -34 -42 4.3
vertex -30 -36 4.7
vertex -34 -36 4.9
endloop
endfacet
facet normal 0.17 0.02 0.98
outer loop
vertex -30 -42 5.2
vertex -26 -42 4.5
vertex -26 -36 4.4
endloop
endfacet
facet normal 0.07 0.08 0.99
outer loop
vertex -30 -42 5.2
vertex -26 -36 4.4
vertex -30 -36 4.7
endloop
endfacet
facet normal -0.12 0.02 0.99
outer loop
vertex -26 -42 4.5
vertex -22 -42 5
vertex -22 -36 4.9
endloop
endfacet
facet normal -0.12 0.02 0.99
outer loop
vertex -26 -42 4.5
vertex -22 -36 4.9
vertex -26 -36 4.4
endloop
endfacet
facet normal -0.17 -0.03 0.98
outer loop
vertex -22 -42 5
vertex -18 -42 5.7
vertex -18 -36 5.9
endloop
endfacet
facet normal -0.24 0.02 0.97
outer loop
vertex -22 -42 5
vertex -18 -36 5.9
vertex -22 -36 4.9
endloop
endfacet
facet normal -0.15 0.02 0.99
outer loop
vertex -18 -42 5.7
vertex -14 -42 6.3
vertex -14 -36 6.2
endloop
endfacet
facet normal -0.07 -0.03 1
outer loop
vertex -18 -42 5.7
vertex -14 -36 6.2
vertex -18 -36 5.9
endloop
endfacet
facet normal 0.2 0.02 0.98
outer loop
vertex -14 -42 6.3
vertex -10 -42 5.5
vertex -10 -36 5.4
endloop
endfacet
facet normal 0.2 0.02 0.98
outer loop
vertex -14 -42 6.3
vertex -10 -36 5.4
vertex -14 -36 6.2
endloop
endfacet
facet normal -0.17 0.05 0.98
outer loop
vertex -10 -42 5.5
vertex -6 -42 6.2
vertex -6 -36 5.9
endloop
endfacet
facet normal -0.12 0.02 0.99
outer loop
vertex -10 -42 5.5
vertex -6 -36 5.9
vertex -10 -36 5.4
endloop
endfacet
facet normal -0.02 0.13 0.99
outer loop
vertex -6 -42 6.2
vertex -2 -42 6.3
vertex -2 -36 5.5
endloop
endfacet
facet normal 0.1 0.05 0.99
outer loop
vertex -6 -42 6.2
vertex -2 -36 5.5
vertex -6 -36 5.9
endloop
endfacet
facet normal 0.02 -0.08 1
outer loop
vertex -2 -42 6.3
vertex 2 -42 6.2
vertex 2 -36 6.7
endloop
endfacet
facet normal -0.29 0.13 0.95
outer loop
vertex -2 -42 6.3
vertex 2 -36 6.7
vertex -2 -36 5.5
endloop
endfacet
facet normal -0.31 0.06 0.95
outer loop
vertex 2 -42 6.2
vertex 6 -42 7.5
vertex 6 -36 7.1
endloop
endfacet
facet normal -0.1 -0.08 0.99
outer loop
vertex 2 -42 6.2
vertex 6 -36 7.1
vertex 2 -36 6.7
endloop
endfacet
facet normal -0.26 0.19 0.95
outer loop
vertex 6 -42 7.5
vertex 10 -42 8.6
vertex 10 -36 7.4
endloop
endfacet
facet normal -0.07 0.07 1
outer loop
vertex 6 -42 7.5
vertex 10 -36 7.4
vertex 6 -36 7.1
endloop
endfacet
facet normal -0.12 0.13 0.98
outer loop
vertex 10 -42 8.6
vertex 14 -42 9.1
vertex 14 -36 8.3
endloop
endfacet
facet normal -0.22 0.19 0.96
outer loop
vertex 10 -42 8.6
vertex 14 -36 8.3
vertex 10 -36 7.4
endloop
endfacet
facet normal -0.15 0.11 0.98
outer loop
vertex 14 -42 9.1
vertex 18 -42 9.7
vertex 18 -36 9
endloop
endfacet
facet normal -0.17 0.13 0.98
outer loop
vertex 14 -42 9.1
vertex 18 -36 9
vertex 14 -36 8.3
endloop
endfacet
facet normal -0.45 0.04 0.89
outer loop
vertex 18 -42 9.7
vertex 22 -42 11.7
vertex 22 -36 11.4
endloop
endfacet
facet normal -0.51 0.1 0.85
outer loop
vertex 18 -42 9.7
vertex 22 -36 11.4
vertex 18 -36 9
endloop
endfacet
facet normal -0.37 0.36 0.86
outer loop
vertex 22 -42 11.7
vertex 26 -42 13.4
vertex 26 -36 10.9
endloop
endfacet
facet normal 0.12 0.05 0.99
outer loop
vertex 22 -42 11.7
vertex 26 -36 10.9
vertex 22 -36 11.4
endloop
endfacet
facet normal -0.48 0.04 0.88
outer loop
vertex 26 -42 13.4
vertex 30 -42 15.6
vertex 30 -36 15.3
endloop
endfacet
facet normal -0.71 0.27 0.65
outer loop
vertex 26 -42 13.4
vertex 30 -36 15.3
vertex 26 -36 10.9
endloop
endfacet
facet normal -0.85 0.16 0.49
outer loop
vertex 30 -42 15.6
vertex 34 -42 22.5
vertex 34 -36 20.5
endloop
endfacet
facet normal -0.79 0.03 0.61
outer loop
vertex 30 -42 15.6
vertex 34 -36 20.5
vertex 30 -36 15.3
endloop
endfacet
facet normal -0.9 0 0.43
outer loop
vertex 34 -42 22.5
vertex 38 -42 30.8
vertex 38 -36 30.8
endloop
endfacet
facet normal -0.93 0.12 0.36
outer loop
vertex 34 -42 22.5
vertex 38 -36 30.8
vertex 34 -36 20.5
endloop
endfacet
facet normal -0.59 -0.2 0.78
outer loop
vertex 38 -42 30.8
vertex 42 -42 33.8
vertex 42 -36 35.3
endloop
endfacet
facet normal -0.75 0 0.66
outer loop
vertex 38 -42 30.8
vertex 42 -36 35.3
vertex 38 -36 30.8
endloop
endfacet
facet normal 0.92 -0.11 0.38
outer loop
vertex 42 -42 33.8
vertex 46 -42 24.2
vertex 46 -36 26
endloop
endfacet
facet normal 0.91 -0.1 0.39
outer loop
vertex 42 -42 33.8
vertex 46 -36 26
vertex 42 -36 35.3
endloop
endfacet
facet normal 0.98 0 0.21
outer loop
vertex 46 -42 24.2
vertex 50 -42 5.9
vertex 50 -36 5.9
endloop
endfacet
facet normal 0.98 -0.06 0.19
outer loop
vertex 46 -42 24.2
vertex 50 -36 5.9
vertex 46 -36 26
endloop
endfacet
facet normal 0.17 0.19 0.97
outer loop
vertex 50 -42 5.9
vertex 54 -42 5.2
vertex 54 -36 4
endloop
endfacet
facet normal 0.43 -0 0.9
outer loop
vertex 50 -42 5.9
vertex 54 -36 4
vertex 50 -36 5.9
endloop
endfacet
facet normal 0.62 0 0.78
outer loop
vertex -54 -36 7.2
vertex -50 -36 4
vertex -50 -30 4
endloop
endfacet
facet normal 0.53 0.1 0.84
outer loop
vertex -54 -36 7.2
vertex -50 -30 4
vertex -54 -30 6.5
endloop
endfacet
facet normal -0.22 0.08 0.97
outer loop
vertex -50 -36 4
vertex -46 -36 4.9
vertex -46 -30 4.4
endloop
endfacet
facet normal -0.1 0 1
outer loop
vertex -50 -36 4
vertex -46 -30 4.4
vertex -50 -30 4
endloop
endfacet
facet normal 0.05 0 1
outer loop
vertex -46 -36 4.9
vertex -42 -36 4.7
vertex -42 -30 4.7
endloop
endfacet
facet normal -0.07 0.08 0.99
outer loop
vertex -46 -36 4.9
vertex -42 -30 4.7
vertex -46 -30 4.4
endloop
endfacet
facet normal 0.17 0 0.99
outer loop
vertex -42 -36 4.7
vertex -38 -36 4
vertex -38 -30 4
endloop
endfacet
facet normal 0.17 -0 0.99
outer loop
vertex -42 -36 4.7
vertex -38 -30 4
vertex -42 -30 4.7
endloop
endfacet
facet normal -0.22 0.14 0.97
outer loop
vertex -38 -36 4
vertex -34 -36 4.9
vertex -34 -30 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38 -36 4
vertex -34 -30 4
vertex -38 -30 4
endloop
endfacet
facet normal 0.05 -0.07 1
outer loop
vertex -34 -36 4.9
vertex -30 -36 4.7
vertex -30 -30 5.1
endloop
endfacet
facet normal -0.26 0.14 0.95
outer loop
vertex -34 -36 4.9
vertex -30 -30 5.1
vertex -34 -30 4
endloop
endfacet
facet normal 0.07 -0.08 0.99
outer loop
vertex -30 -36 4.7
vertex -26 -36 4.4
vertex -26 -30 4.9
endloop
endfacet
facet normal 0.05 -0.07 1
outer loop
vertex -30 -36 4.7
vertex -26 -30 4.9
vertex -30 -30 5.1
endloop
endfacet
facet normal -0.12 -0.13 0.98
outer loop
vertex -26 -36 4.4
vertex -22 -36 4.9
vertex -22 -30 5.7
endloop
endfacet
facet normal -0.2 -0.08 0.98
outer loop
vertex -26 -36 4.4
vertex -22 -30 5.7
vertex -26 -30 4.9
endloop
endfacet
facet normal -0.24 0.06 0.97
outer loop
vertex -22 -36 4.9
vertex -18 -36 5.9
vertex -18 -30 5.5
endloop
endfacet
facet normal 0.05 -0.13 0.99
outer loop
vertex -22 -36 4.9
vertex -18 -30 5.5
vertex -22 -30 5.7
endloop
endfacet
facet normal -0.07 0.05 1
outer loop
vertex -18 -36 5.9
vertex -14 -36 6.2
vertex -14 -30 5.9
endloop
endfacet
facet normal -0.1 0.07 0.99
outer loop
vertex -18 -36 5.9
vertex -14 -30 5.9
vertex -18 -30 5.5
endloop
endfacet
facet normal 0.2 0.02 0.98
outer loop
vertex -14 -36 6.2
vertex -10 -36 5.4
vertex -10 -30 5.3
endloop
endfacet
facet normal 0.15 0.05 0.99
outer loop
vertex -14 -36 6.2
vertex -10 -30 5.3
vertex -14 -30 5.9
endloop
endfacet
facet normal -0.12 -0.05 0.99
outer loop
vertex -10 -36 5.4
vertex -6 -36 5.9
vertex -6 -30 6.2
endloop
endfacet
facet normal -0.22 0.02 0.98
outer loop
vertex -10 -36 5.4
vertex -6 -30 6.2
vertex -10 -30 5.3
endloop
endfacet
facet normal 0.1 -0.08 0.99
outer loop
vertex -6 -36 5.9
vertex -2 -36 5.5
vertex -2 -30 6
endloop
endfacet
facet normal 0.05 -0.05 1
outer loop
vertex -6 -36 5.9
vertex -2 -30 6
vertex -6 -30 6.2
endloop
endfacet
facet normal -0.29 0.06 0.96
outer loop
vertex -2 -36 5.5
vertex 2 -36 6.7
vertex 2 -30 6.3
endloop
endfacet
facet normal -0.07 -0.08 0.99
outer loop
vertex -2 -36 5.5
vertex 2 -30 6.3
vertex -2 -30 6
endloop
endfacet
facet normal -0.1 -0.02 0.99
outer loop
vertex 2 -36 6.7
vertex 6 -36 7.1
vertex 6 -30 7.2
endloop
endfacet
facet normal -0.22 0.06 0.97
outer loop
vertex 2 -36 6.7
vertex 6 -30 7.2
vertex 2 -30 6.3
endloop
endfacet
facet normal -0.07 0.05 1
outer loop
vertex 6 -36 7.1
vertex 10 -36 7.4
vertex 10 -30 7.1
endloop
endfacet
facet normal 0.02 -0.02 1
outer loop
vertex 6 -36 7.1
vertex 10 -30 7.1
vertex 6 -30 7.2
endloop
endfacet
facet normal -0.22 -0.06 0.97
outer loop
vertex 10 -36 7.4
vertex 14 -36 8.3
vertex 14 -30 8.7
endloop
endfacet
facet normal -0.37 0.05 0.93
outer loop
vertex 10 -36 7.4
vertex 14 -30 8.7
vertex 10 -30 7.1
endloop
endfacet
facet normal -0.17 -0.1 0.98
outer loop
vertex 14 -36 8.3
vertex 18 -36 9
vertex 18 -30 9.6
endloop
endfacet
facet normal -0.22 -0.06 0.97
outer loop
vertex 14 -36 8.3
vertex 18 -30 9.6
vertex 14 -30 8.7
endloop
endfacet
facet normal -0.51 0.14 0.85
outer loop
vertex 18 -36 9
vertex 22 -36 11.4
vertex 22 -30 10.4
endloop
endfacet
facet normal -0.2 -0.1 0.98
outer loop
vertex 18 -36 9
vertex 22 -30 10.4
vertex 18 -30 9.6
endloop
endfacet
facet normal 0.11 -0.41 0.91
outer loop
vertex 22 -36 11.4
vertex 26 -36 10.9
vertex 26 -30 13.6
endloop
endfacet
facet normal -0.62 0.13 0.77
outer loop
vertex 22 -36 11.4
vertex 26 -30 13.6
vertex 22 -30 10.4
endloop
endfacet
facet normal -0.74 0.03 0.67
outer loop
vertex 26 -36 10.9
vertex 30 -36 15.3
vertex 30 -30 15
endloop
endfacet
facet normal -0.3 -0.39 0.87
outer loop
vertex 26 -36 10.9
vertex 30 -30 15
vertex 26 -30 13.6
endloop
endfacet
facet normal -0.79 0.09 0.61
outer loop
vertex 30 -36 15.3
vertex 34 -36 20.5
vertex 34 -30 19.6
endloop
endfacet
facet normal -0.75 0.03 0.66
outer loop
vertex 30 -36 15.3
vertex 34 -30 19.6
vertex 30 -30 15
endloop
endfacet
facet normal -0.93 0.07 0.36
outer loop
vertex 34 -36 20.5
vertex 38 -36 30.8
vertex 38 -30 29.7
endloop
endfacet
facet normal -0.93 0.06 0.37
outer loop
vertex 34 -36 20.5
vertex 38 -30 29.7
vertex 34 -30 19.6
endloop
endfacet
facet normal -0.75 -0.02 0.66
outer loop
vertex 38 -36 30.8
vertex 42 -36 35.3
vertex 42 -30 35.5
endloop
endfacet
facet normal -0.82 0.1 0.56
outer loop
vertex 38 -36 30.8
vertex 42 -30 35.5
vertex 38 -30 29.7
endloop
endfacet
facet normal 0.92 -0.07 0.39
outer loop
vertex 42 -36 35.3
vertex 46 -36 26
vertex 46 -30 27
endloop
endfacet
facet normal 0.9 -0.01 0.43
outer loop
vertex 42 -36 35.3
vertex 46 -30 27
vertex 42 -30 35.5
endloop
endfacet
facet normal 0.98 0.04 0.2
outer loop
vertex 46 -36 26
vertex 50 -36 5.9
vertex 50 -30 4.7
endloop
endfacet
facet normal 0.98 -0.03 0.18
outer loop
vertex 46 -36 26
vertex 50 -30 4.7
vertex 46 -30 27
endloop
endfacet
facet normal 0.43 -0.06 0.9
outer loop
vertex 50 -36 5.9
vertex 54 -36 4
vertex 54 -30 4.4
endloop
endfacet
facet normal 0.07 0.2 0.98
outer loop
vertex 50 -36 5.9
vertex 54 -30 4.4
vertex 50 -30 4.7
endloop
endfacet
facet normal 0.53 0.01 0.85
outer loop
vertex -54 -30 6.5
vertex -50 -30 4
vertex -50 -24 3.9
endloop
endfacet
facet normal 0.45 0.09 0.89
outer loop
vertex -54 -30 6.5
vertex -50 -24 3.9
vertex -54 -24 5.9
endloop
endfacet
facet normal -0.1 0.08 0.99
outer loop
vertex -50 -30 4
vertex -46 -30 4.4
vertex -46 -24 3.9
endloop
endfacet
facet normal 0 0.02 1
outer loop
vertex -50 -30 4
vertex -46 -24 3.9
vertex -50 -24 3.9
endloop
endfacet
facet normal -0.07 0.27 0.96
outer loop
vertex -46 -30 4.4
vertex -42 -30 4.7
vertex -42 -24 3
endloop
endfacet
facet normal 0.22 0.08 0.97
outer loop
vertex -46 -30 4.4
vertex -42 -24 3
vertex -46 -24 3.9
endloop
endfacet
facet normal 0.17 -0.13 0.98
outer loop
vertex -42 -30 4.7
vertex -38 -30 4
vertex -38 -24 4.8
endloop
endfacet
facet normal -0.4 0.25 0.88
outer loop
vertex -42 -30 4.7
vertex -38 -24 4.8
vertex -42 -24 3
endloop
endfacet
facet normal -0 0.02 1
outer loop
vertex -38 -30 4
vertex -34 -30 4
vertex -34 -24 3.9
endloop
endfacet
facet normal 0.22 -0.13 0.97
outer loop
vertex -38 -30 4
vertex -34 -24 3.9
vertex -38 -24 4.8
endloop
endfacet
facet normal -0.26 0.05 0.96
outer loop
vertex -34 -30 4
vertex -30 -30 5.1
vertex -30 -24 4.8
endloop
endfacet
facet normal -0.22 0.02 0.98
outer loop
vertex -34 -30 4
vertex -30 -24 4.8
vertex -34 -24 3.9
endloop
endfacet
facet normal 0.05 0.02 1
outer loop
vertex -30 -30 5.1
vertex -26 -30 4.9
vertex -26 -24 4.8
endloop
endfacet
facet normal 0 0.05 1
outer loop
vertex -30 -30 5.1
vertex -26 -24 4.8
vertex -30 -24 4.8
endloop
endfacet
facet normal -0.2 0.1 0.98
outer loop
vertex -26 -30 4.9
vertex -22 -30 5.7
vertex -22 -24 5.1
endloop
endfacet
facet normal -0.07 0.02 1
outer loop
vertex -26 -30 4.9
vertex -22 -24 5.1
vertex -26 -24 4.8
endloop
endfacet
facet normal 0.05 0.07 1
outer loop
vertex -22 -30 5.7
vertex -18 -30 5.5
vertex -18 -24 5.1
endloop
endfacet
facet normal 0 0.1 1
outer loop
vertex -22 -30 5.7
vertex -18 -24 5.1
vertex -22 -24 5.1
endloop
endfacet
facet normal -0.1 0.18 0.98
outer loop
vertex -18 -30 5.5
vertex -14 -30 5.9
vertex -14 -24 4.8
endloop
endfacet
facet normal 0.07 0.07 1
outer loop
vertex -18 -30 5.5
vertex -14 -24 4.8
vertex -18 -24 5.1
endloop
endfacet
facet normal 0.15 -0.1 0.98
outer loop
vertex -14 -30 5.9
vertex -10 -30 5.3
vertex -10 -24 5.9
endloop
endfacet
facet normal -0.26 0.17 0.95
outer loop
vertex -14 -30 5.9
vertex -10 -24 5.9
vertex -14 -24 4.8
endloop
endfacet
facet normal -0.22 0.02 0.98
outer loop
vertex -10 -30 5.3
vertex -6 -30 6.2
vertex -6 -24 6.1
endloop
endfacet
facet normal -0.05 -0.1 0.99
outer loop
vertex -10 -30 5.3
vertex -6 -24 6.1
vertex -10 -24 5.9
endloop
endfacet
facet normal 0.05 0.23 0.97
outer loop
vertex -6 -30 6.2
vertex -2 -30 6
vertex -2 -24 4.6
endloop
endfacet
facet normal 0.35 0.02 0.94
outer loop
vertex -6 -30 6.2
vertex -2 -24 4.6
vertex -6 -24 6.1
endloop
endfacet
facet normal -0.07 0.03 1
outer loop
vertex -2 -30 6
vertex 2 -30 6.3
vertex 2 -24 6.1
endloop
endfacet
facet normal -0.34 0.21 0.91
outer loop
vertex -2 -30 6
vertex 2 -24 6.1
vertex -2 -24 4.6
endloop
endfacet
facet normal -0.22 0.14 0.97
outer loop
vertex 2 -30 6.3
vertex 6 -30 7.2
vertex 6 -24 6.3
endloop
endfacet
facet normal -0.05 0.03 1
outer loop
vertex 2 -30 6.3
vertex 6 -24 6.3
vertex 2 -24 6.1
endloop
endfacet
facet normal 0.02 -0.02 1
outer loop
vertex 6 -30 7.2
vertex 10 -30 7.1
vertex 10 -24 7.2
endloop
endfacet
facet normal -0.22 0.14 0.97
outer loop
vertex 6 -30 7.2
vertex 10 -24 7.2
vertex 6 -24 6.3
endloop
endfacet
facet normal -0.37 0.11 0.92
outer loop
vertex 10 -30 7.1
vertex 14 -30 8.7
vertex 14 -24 8
endloop
endfacet
facet normal -0.2 -0.02 0.98
outer loop
vertex 10 -30 7.1
vertex 14 -24 8
vertex 10 -24 7.2
endloop
endfacet
facet normal -0.22 0.19 0.96
outer loop
vertex 14 -30 8.7
vertex 18 -30 9.6
vertex 18 -24 8.4
endloop
endfacet
facet normal -0.1 0.12 0.99
outer loop
vertex 14 -30 8.7
vertex 18 -24 8.4
vertex 14 -24 8
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 18 -30 9.6
vertex 22 -30 10.4
vertex 22 -24 8.9
endloop
endfacet
facet normal -0.12 0.19 0.97
outer loop
vertex 18 -30 9.6
vertex 22 -24 8.9
vertex 18 -24 8.4
endloop
endfacet
facet normal -0.58 0.36 0.73
outer loop
vertex 22 -30 10.4
vertex 26 -30 13.6
vertex 26 -24 10.6
endloop
endfacet
facet normal -0.38 0.22 0.9
outer loop
vertex 22 -30 10.4
vertex 26 -24 10.6
vertex 22 -24 8.9
endloop
endfacet
facet normal -0.31 0.34 0.89
outer loop
vertex 26 -30 13.6
vertex 30 -30 15
vertex 30 -24 12.7
endloop
endfacet
facet normal -0.43 0.4 0.81
outer loop
vertex 26 -30 13.6
vertex 30 -24 12.7
vertex 26 -24 10.6
endloop
endfacet
facet normal -0.74 0.18 0.65
outer loop
vertex 30 -30 15
vertex 34 -30 19.6
vertex 34 -24 17.9
endloop
endfacet
facet normal -0.77 0.23 0.59
outer loop
vertex 30 -30 15
vertex 34 -24 17.9
vertex 30 -24 12.7
endloop
endfacet
facet normal -0.92 0.15 0.36
outer loop
vertex 34 -30 19.6
vertex 38 -30 29.7
vertex 38 -24 27.2
endloop
endfacet
facet normal -0.91 0.11 0.39
outer loop
vertex 34 -30 19.6
vertex 38 -24 27.2
vertex 34 -24 17.9
endloop
endfacet
facet normal -0.8 -0.25 0.55
outer loop
vertex 38 -30 29.7
vertex 42 -30 35.5
vertex 42 -24 38.2
endloop
endfacet
facet normal -0.93 0.14 0.34
outer loop
vertex 38 -30 29.7
vertex 42 -24 38.2
vertex 38 -24 27.2
endloop
endfacet
facet normal 0.88 -0.21 0.42
outer loop
vertex 42 -30 35.5
vertex 46 -30 27
vertex 46 -24 30.1
endloop
endfacet
facet normal 0.88 -0.2 0.43
outer loop
vertex 42 -30 35.5
vertex 46 -24 30.1
vertex 42 -24 38.2
endloop
endfacet
facet normal 0.98 -0.05 0.18
outer loop
vertex 46 -30 27
vertex 50 -30 4.7
vertex 50 -24 6.4
endloop
endfacet
facet normal 0.98 -0.09 0.17
outer loop
vertex 46 -30 27
vertex 50 -24 6.4
vertex 46 -24 30.1
endloop
endfacet
facet normal 0.07 -0.2 0.98
outer loop
vertex 50 -30 4.7
vertex 54 -30 4.4
vertex 54 -24 5.6
endloop
endfacet
facet normal 0.19 -0.27 0.94
outer loop
vertex 50 -30 4.7
vertex 54 -24 5.6
vertex 50 -24 6.4
endloop
endfacet
facet normal 0.45 -0.07 0.89
outer loop
vertex -54 -24 5.9
vertex -50 -24 3.9
vertex -50 -18 4.4
endloop
endfacet
facet normal 0.45 -0.07 0.89
outer loop
vertex -54 -24 5.9
vertex -50 -18 4.4
vertex -54 -18 6.4
endloop
endfacet
facet normal -0 0.02 1
outer loop
vertex -50 -24 3.9
vertex -46 -24 3.9
vertex -46 -18 3.8
endloop
endfacet
facet normal 0.15 -0.08 0.99
outer loop
vertex -50 -24 3.9
vertex -46 -18 3.8
vertex -50 -18 4.4
endloop
endfacet
facet normal 0.21 -0.3 0.93
outer loop
vertex -46 -24 3.9
vertex -42 -24 3
vertex -42 -18 4.9
endloop
endfacet
facet normal -0.27 0.02 0.96
outer loop
vertex -46 -24 3.9
vertex -42 -18 4.9
vertex -46 -18 3.8
endloop
endfacet
facet normal -0.41 -0.03 0.91
outer loop
vertex -42 -24 3
vertex -38 -24 4.8
vertex -38 -18 5
endloop
endfacet
facet normal -0.02 -0.3 0.95
outer loop
vertex -42 -24 3
vertex -38 -18 5
vertex -42 -18 4.9
endloop
endfacet
facet normal 0.21 -0.21 0.95
outer loop
vertex -38 -24 4.8
vertex -34 -24 3.9
vertex -34 -18 5.2
endloop
endfacet
facet normal -0.05 -0.03 1
outer loop
vertex -38 -24 4.8
vertex -34 -18 5.2
vertex -38 -18 5
endloop
endfacet
facet normal -0.22 0.1 0.97
outer loop
vertex -34 -24 3.9
vertex -30 -24 4.8
vertex -30 -18 4.2
endloop
endfacet
facet normal 0.24 -0.21 0.95
outer loop
vertex -34 -24 3.9
vertex -30 -18 4.2
vertex -34 -18 5.2
endloop
endfacet
facet normal -0 0.02 1
outer loop
vertex -30 -24 4.8
vertex -26 -24 4.8
vertex -26 -18 4.7
endloop
endfacet
facet normal -0.12 0.1 0.99
outer loop
vertex -30 -24 4.8
vertex -26 -18 4.7
vertex -30 -18 4.2
endloop
endfacet
facet normal -0.07 0.21 0.97
outer loop
vertex -26 -24 4.8
vertex -22 -24 5.1
vertex -22 -18 3.8
endloop
endfacet
facet normal 0.22 0.02 0.98
outer loop
vertex -26 -24 4.8
vertex -22 -18 3.8
vertex -26 -18 4.7
endloop
endfacet
facet normal -0 0.03 1
outer loop
vertex -22 -24 5.1
vertex -18 -24 5.1
vertex -18 -18 4.9
endloop
endfacet
facet normal -0.26 0.2 0.94
outer loop
vertex -22 -24 5.1
vertex -18 -18 4.9
vertex -22 -18 3.8
endloop
endfacet
facet normal 0.07 -0.02 1
outer loop
vertex -18 -24 5.1
vertex -14 -24 4.8
vertex -14 -18 4.9
endloop
endfacet
facet normal 0 0.03 1
outer loop
vertex -18 -24 5.1
vertex -14 -18 4.9
vertex -18 -18 4.9
endloop
endfacet
facet normal -0.26 0.05 0.96
outer loop
vertex -14 -24 4.8
vertex -10 -24 5.9
vertex -10 -18 5.6
endloop
endfacet
facet normal -0.17 -0.02 0.98
outer loop
vertex -14 -24 4.8
vertex -10 -18 5.6
vertex -14 -18 4.9
endloop
endfacet
facet normal -0.05 0.02 1
outer loop
vertex -10 -24 5.9
vertex -6 -24 6.1
vertex -6 -18 6
endloop
endfacet
facet normal -0.1 0.05 0.99
outer loop
vertex -10 -24 5.9
vertex -6 -18 6
vertex -10 -18 5.6
endloop
endfacet
facet normal 0.34 -0.21 0.91
outer loop
vertex -6 -24 6.1
vertex -2 -24 4.6
vertex -2 -18 6
endloop
endfacet
facet normal 0 0.02 1
outer loop
vertex -6 -24 6.1
vertex -2 -18 6
vertex -6 -18 6
endloop
endfacet
facet normal -0.35 -0.06 0.93
outer loop
vertex -2 -24 4.6
vertex 2 -24 6.1
vertex 2 -18 6.5
endloop
endfacet
facet normal -0.12 -0.23 0.97
outer loop
vertex -2 -24 4.6
vertex 2 -18 6.5
vertex -2 -18 6
endloop
endfacet
facet normal -0.05 0.02 1
outer loop
vertex 2 -24 6.1
vertex 6 -24 6.3
vertex 6 -18 6.2
endloop
endfacet
facet normal 0.07 -0.07 1
outer loop
vertex 2 -24 6.1
vertex 6 -18 6.2
vertex 2 -18 6.5
endloop
endfacet
facet normal -0.22 0.18 0.96
outer loop
vertex 6 -24 6.3
vertex 10 -24 7.2
vertex 10 -18 6.1
endloop
endfacet
facet normal 0.02 0.02 1
outer loop
vertex 6 -24 6.3
vertex 10 -18 6.1
vertex 6 -18 6.2
endloop
endfacet
facet normal -0.2 0.1 0.98
outer loop
vertex 10 -24 7.2
vertex 14 -24 8
vertex 14 -18 7.4
endloop
endfacet
facet normal -0.3 0.17 0.94
outer loop
vertex 10 -24 7.2
vertex 14 -18 7.4
vertex 10 -18 6.1
endloop
endfacet
facet normal -0.1 0.05 0.99
outer loop
vertex 14 -24 8
vertex 18 -24 8.4
vertex 18 -18 8.1
endloop
endfacet
facet normal -0.17 0.1 0.98
outer loop
vertex 14 -24 8
vertex 18 -18 8.1
vertex 14 -18 7.4
endloop
endfacet
facet normal -0.12 0.05 0.99
outer loop
vertex 18 -24 8.4
vertex 22 -24 8.9
vertex 22 -18 8.6
endloop
endfacet
facet normal -0.12 0.05 0.99
outer loop
vertex 18 -24 8.4
vertex 22 -18 8.6
vertex 18 -18 8.1
endloop
endfacet
facet normal -0.39 0.08 0.92
outer loop
vertex 22 -24 8.9
vertex 26 -24 10.6
vertex 26 -18 10.1
endloop
endfacet
facet normal -0.35 0.05 0.94
outer loop
vertex 22 -24 8.9
vertex 26 -18 10.1
vertex 22 -18 8.6
endloop
endfacet
facet normal -0.46 0.1 0.88
outer loop
vertex 26 -24 10.6
vertex 30 -24 12.7
vertex 30 -18 12
endloop
endfacet
facet normal -0.43 0.08 0.9
outer loop
vertex 26 -24 10.6
vertex 30 -18 12
vertex 26 -18 10.1
endloop
endfacet
facet normal -0.76 0.27 0.59
outer loop
vertex 30 -24 12.7
vertex 34 -24 17.9
vertex 34 -18 15.1
endloop
endfacet
facet normal -0.61 0.09 0.79
outer loop
vertex 30 -24 12.7
vertex 34 -18 15.1
vertex 30 -18 12
endloop
endfacet
facet normal -0.91 0.17 0.39
outer loop
vertex 34 -24 17.9
vertex 38 -24 27.2
vertex 38 -18 24.6
endloop
endfacet
facet normal -0.91 0.18 0.38
outer loop
vertex 34 -24 17.9
vertex 38 -18 24.6
vertex 34 -18 15.1
endloop
endfacet
facet normal -0.93 0.11 0.34
outer loop
vertex 38 -24 27.2
vertex 42 -24 38.2
vertex 42 -18 36.2
endloop
endfacet
facet normal -0.94 0.14 0.32
outer loop
vertex 38 -24 27.2
vertex 42 -18 36.2
vertex 38 -18 24.6
endloop
endfacet
facet normal 0.82 -0.4 0.4
outer loop
vertex 42 -24 38.2
vertex 46 -24 30.1
vertex 46 -18 36.1
endloop
endfacet
facet normal 0.02 0.32 0.95
outer loop
vertex 42 -24 38.2
vertex 46 -18 36.1
vertex 42 -18 36.2
endloop
endfacet
facet normal 0.99 -0.02 0.17
outer loop
vertex 46 -24 30.1
vertex 50 -24 6.4
vertex 50 -18 7.1
endloop
endfacet
facet normal 0.98 -0.14 0.14
outer loop
vertex 46 -24 30.1
vertex 50 -18 7.1
vertex 46 -18 36.1
endloop
endfacet
facet normal 0.19 0.28 0.94
outer loop
vertex 50 -24 6.4
vertex 54 -24 5.6
vertex 54 -18 3.8
endloop
endfacet
facet normal 0.63 -0.09 0.77
outer loop
vertex 50 -24 6.4
vertex 54 -18 3.8
vertex 50 -18 7.1
endloop
endfacet
facet normal 0.45 0.03 0.89
outer loop
vertex -54 -18 6.4
vertex -50 -18 4.4
vertex -50 -12 4.2
endloop
endfacet
facet normal 0.53 -0.04 0.85
outer loop
vertex -54 -18 6.4
vertex -50 -12 4.2
vertex -54 -12 6.7
endloop
endfacet
facet normal 0.15 0.13 0.98
outer loop
vertex -50 -18 4.4
vertex -46 -18 3.8
vertex -46 -12 3
endloop
endfacet
facet normal 0.29 0.03 0.96
outer loop
vertex -50 -18 4.4
vertex -46 -12 3
vertex -50 -12 4.2
endloop
endfacet
facet normal -0.26 0.11 0.96
outer loop
vertex -46 -18 3.8
vertex -42 -18 4.9
vertex -42 -12 4.2
endloop
endfacet
facet normal -0.29 0.13 0.95
outer loop
vertex -46 -18 3.8
vertex -42 -12 4.2
vertex -46 -12 3
endloop
endfacet
facet normal -0.02 0.08 1
outer loop
vertex -42 -18 4.9
vertex -38 -18 5
vertex -38 -12 4.5
endloop
endfacet
facet normal -0.07 0.12 0.99
outer loop
vertex -42 -18 4.9
vertex -38 -12 4.5
vertex -42 -12 4.2
endloop
endfacet
facet normal -0.05 -0.12 0.99
outer loop
vertex -38 -18 5
vertex -34 -18 5.2
vertex -34 -12 5.9
endloop
endfacet
facet normal -0.33 0.08 0.94
outer loop
vertex -38 -18 5
vertex -34 -12 5.9
vertex -38 -12 4.5
endloop
endfacet
facet normal 0.24 -0.08 0.97
outer loop
vertex -34 -18 5.2
vertex -30 -18 4.2
vertex -30 -12 4.7
endloop
endfacet
facet normal 0.29 -0.11 0.95
outer loop
vertex -34 -18 5.2
vertex -30 -12 4.7
vertex -34 -12 5.9
endloop
endfacet
facet normal -0.12 0.08 0.99
outer loop
vertex -30 -18 4.2
vertex -26 -18 4.7
vertex -26 -12 4.2
endloop
endfacet
facet normal 0.12 -0.08 0.99
outer loop
vertex -30 -18 4.2
vertex -26 -12 4.2
vertex -30 -12 4.7
endloop
endfacet
facet normal 0.22 0.13 0.97
outer loop
vertex -26 -18 4.7
vertex -22 -18 3.8
vertex -22 -12 3
endloop
endfacet
facet normal 0.29 0.08 0.95
outer loop
vertex -26 -18 4.7
vertex -22 -12 3
vertex -26 -12 4.2
endloop
endfacet
facet normal -0.27 -0.03 0.96
outer loop
vertex -22 -18 3.8
vertex -18 -18 4.9
vertex -18 -12 5.1
endloop
endfacet
facet normal -0.46 0.12 0.88
outer loop
vertex -22 -18 3.8
vertex -18 -12 5.1
vertex -22 -12 3
endloop
endfacet
facet normal -0 0.07 1
outer loop
vertex -18 -18 4.9
vertex -14 -18 4.9
vertex -14 -12 4.5
endloop
endfacet
facet normal 0.15 -0.03 0.99
outer loop
vertex -18 -18 4.9
vertex -14 -12 4.5
vertex -18 -12 5.1
endloop
endfacet
facet normal -0.17 -0.07 0.98
outer loop
vertex -14 -18 4.9
vertex -10 -18 5.6
vertex -10 -12 6
endloop
endfacet
facet normal -0.35 0.06 0.93
outer loop
vertex -14 -18 4.9
vertex -10 -12 6
vertex -14 -12 4.5
endloop
endfacet
facet normal -0.1 0 1
outer loop
vertex -10 -18 5.6
vertex -6 -18 6
vertex -6 -12 6
endloop
endfacet
facet normal 0 -0.07 1
outer loop
vertex -10 -18 5.6
vertex -6 -12 6
vertex -10 -12 6
endloop
endfacet
facet normal 0 -0.03 1
outer loop
vertex -6 -18 6
vertex -2 -18 6
vertex -2 -12 6.2
endloop
endfacet
facet normal -0.05 0 1
outer loop
vertex -6 -18 6
vertex -2 -12 6.2
vertex -6 -12 6
endloop
endfacet
facet normal -0.12 0.13 0.98
outer loop
vertex -2 -18 6
vertex 2 -18 6.5
vertex 2 -12 5.7
endloop
endfacet
facet normal 0.12 -0.03 0.99
outer loop
vertex -2 -18 6
vertex 2 -12 5.7
vertex -2 -12 6.2
endloop
endfacet
facet normal 0.07 -0.02 1
outer loop
vertex 2 -18 6.5
vertex 6 -18 6.2
vertex 6 -12 6.3
endloop
endfacet
facet normal -0.15 0.13 0.98
outer loop
vertex 2 -18 6.5
vertex 6 -12 6.3
vertex 2 -12 5.7
endloop
endfacet
facet normal 0.02 -0.05 1
outer loop
vertex 6 -18 6.2
vertex 10 -18 6.1
vertex 10 -12 6.4
endloop
endfacet
facet normal -0.02 -0.02 1
outer loop
vertex 6 -18 6.2
vertex 10 -12 6.4
vertex 6 -12 6.3
endloop
endfacet
facet normal -0.31 0.08 0.95
outer loop
vertex 10 -18 6.1
vertex 14 -18 7.4
vertex 14 -12 6.9
endloop
endfacet
facet normal -0.12 -0.05 0.99
outer loop
vertex 10 -18 6.1
vertex 14 -12 6.9
vertex 10 -12 6.4
endloop
endfacet
facet normal -0.17 0.07 0.98
outer loop
vertex 14 -18 7.4
vertex 18 -18 8.1
vertex 18 -12 7.7
endloop
endfacet
facet normal -0.2 0.08 0.98
outer loop
vertex 14 -18 7.4
vertex 18 -12 7.7
vertex 14 -12 6.9
endloop
endfacet
facet normal -0.12 0.13 0.98
outer loop
vertex 18 -18 8.1
vertex 22 -18 8.6
vertex 22 -12 7.8
endloop
endfacet
facet normal -0.02 0.07 1
outer loop
vertex 18 -18 8.1
vertex 22 -12 7.8
vertex 18 -12 7.7
endloop
endfacet
facet normal -0.35 0.05 0.94
outer loop
vertex 22 -18 8.6
vertex 26 -18 10.1
vertex 26 -12 9.8
endloop
endfacet
facet normal -0.44 0.12 0.89
outer loop
vertex 22 -18 8.6
vertex 26 -12 9.8
vertex 22 -12 7.8
endloop
endfacet
facet normal -0.43 0 0.9
outer loop
vertex 26 -18 10.1
vertex 30 -18 12
vertex 30 -12 12
endloop
endfacet
facet normal -0.48 0.04 0.88
outer loop
vertex 26 -18 10.1
vertex 30 -12 12
vertex 26 -12 9.8
endloop
endfacet
facet normal -0.6 0.23 0.77
outer loop
vertex 30 -18 12
vertex 34 -18 15.1
vertex 34 -12 13.3
endloop
endfacet
facet normal -0.31 0 0.95
outer loop
vertex 30 -18 12
vertex 34 -12 13.3
vertex 30 -12 12
endloop
endfacet
facet normal -0.91 0.18 0.38
outer loop
vertex 34 -18 15.1
vertex 38 -18 24.6
vertex 38 -12 21.7
endloop
endfacet
facet normal -0.9 0.13 0.43
outer loop
vertex 34 -18 15.1
vertex 38 -12 21.7
vertex 34 -12 13.3
endloop
endfacet
facet normal -0.95 -0.02 0.33
outer loop
vertex 38 -18 24.6
vertex 42 -18 36.2
vertex 42 -12 36.5
endloop
endfacet
facet normal -0.96 0.13 0.26
outer loop
vertex 38 -18 24.6
vertex 42 -12 36.5
vertex 38 -12 21.7
endloop
endfacet
facet normal 0.02 -0.33 0.94
outer loop
vertex 42 -18 36.2
vertex 46 -18 36.1
vertex 46 -12 38.2
endloop
endfacet
facet normal -0.39 -0.05 0.92
outer loop
vertex 42 -18 36.2
vertex 46 -12 38.2
vertex 42 -12 36.5
endloop
endfacet
facet normal 0.99 -0.03 0.14
outer loop
vertex 46 -18 36.1
vertex 50 -18 7.1
vertex 50 -12 8.5
endloop
endfacet
facet normal 0.99 -0.05 0.13
outer loop
vertex 46 -18 36.1
vertex 50 -12 8.5
vertex 46 -12 38.2
endloop
endfacet
facet normal 0.62 -0.23 0.75
outer loop
vertex 50 -18 7.1
vertex 54 -18 3.8
vertex 54 -12 5.6
endloop
endfacet
facet normal 0.58 -0.19 0.8
outer loop
vertex 50 -18 7.1
vertex 54 -12 5.6
vertex 50 -12 8.5
endloop
endfacet
facet normal 0.53 -0.03 0.85
outer loop
vertex -54 -12 6.7
vertex -50 -12 4.2
vertex -50 -6 4.4
endloop
endfacet
facet normal 0.53 -0.03 0.85
outer loop
vertex -54 -12 6.7
vertex -50 -6 4.4
vertex -54 -6 6.9
endloop
endfacet
facet normal 0.27 -0.29 0.92
outer loop
vertex -50 -12 4.2
vertex -46 -12 3
vertex -46 -6 4.9
endloop
endfacet
facet normal -0.12 -0.03 0.99
outer loop
vertex -50 -12 4.2
vertex -46 -6 4.9
vertex -50 -6 4.4
endloop
endfacet
facet normal -0.29 -0.08 0.95
outer loop
vertex -46 -12 3
vertex -42 -12 4.2
vertex -42 -6 4.7
endloop
endfacet
facet normal 0.05 -0.3 0.95
outer loop
vertex -46 -12 3
vertex -42 -6 4.7
vertex -46 -6 4.9
endloop
endfacet
facet normal -0.07 -0.08 0.99
outer loop
vertex -42 -12 4.2
vertex -38 -12 4.5
vertex -38 -6 5
endloop
endfacet
facet normal -0.07 -0.08 0.99
outer loop
vertex -42 -12 4.2
vertex -38 -6 5
vertex -42 -6 4.7
endloop
endfacet
facet normal -0.31 0.31 0.9
outer loop
vertex -38 -12 4.5
vertex -34 -12 5.9
vertex -34 -6 3.8
endloop
endfacet
facet normal 0.29 -0.08 0.95
outer loop
vertex -38 -12 4.5
vertex -34 -6 3.8
vertex -38 -6 5
endloop
endfacet
facet normal 0.29 -0.03 0.96
outer loop
vertex -34 -12 5.9
vertex -30 -12 4.7
vertex -30 -6 4.9
endloop
endfacet
facet normal -0.25 0.32 0.91
outer loop
vertex -34 -12 5.9
vertex -30 -6 4.9
vertex -34 -6 3.8
endloop
endfacet
facet normal 0.12 -0.19 0.97
outer loop
vertex -30 -12 4.7
vertex -26 -12 4.2
vertex -26 -6 5.4
endloop
endfacet
facet normal -0.12 -0.03 0.99
outer loop
vertex -30 -12 4.7
vertex -26 -6 5.4
vertex -30 -6 4.9
endloop
endfacet
facet normal 0.27 -0.33 0.9
outer loop
vertex -26 -12 4.2
vertex -22 -12 3
vertex -22 -6 5.2
endloop
endfacet
facet normal 0.05 -0.2 0.98
outer loop
vertex -26 -12 4.2
vertex -22 -6 5.2
vertex -26 -6 5.4
endloop
endfacet
facet normal -0.46 0.03 0.89
outer loop
vertex -22 -12 3
vertex -18 -12 5.1
vertex -18 -6 4.9
endloop
endfacet
facet normal 0.07 -0.34 0.94
outer loop
vertex -22 -12 3
vertex -18 -6 4.9
vertex -22 -6 5.2
endloop
endfacet
facet normal 0.15 -0.07 0.99
outer loop
vertex -18 -12 5.1
vertex -14 -12 4.5
vertex -14 -6 4.9
endloop
endfacet
facet normal 0 0.03 1
outer loop
vertex -18 -12 5.1
vertex -14 -6 4.9
vertex -18 -6 4.9
endloop
endfacet
facet normal -0.35 0.03 0.94
outer loop
vertex -14 -12 4.5
vertex -10 -12 6
vertex -10 -6 5.8
endloop
endfacet
facet normal -0.22 -0.06 0.97
outer loop
vertex -14 -12 4.5
vertex -10 -6 5.8
vertex -14 -6 4.9
endloop
endfacet
facet normal 0 -0.07 1
outer loop
vertex -10 -12 6
vertex -6 -12 6
vertex -6 -6 6.4
endloop
endfacet
facet normal -0.15 0.03 0.99
outer loop
vertex -10 -12 6
vertex -6 -6 6.4
vertex -10 -6 5.8
endloop
endfacet
facet normal -0.05 0.21 0.98
outer loop
vertex -6 -12 6
vertex -2 -12 6.2
vertex -2 -6 4.9
endloop
endfacet
facet normal 0.35 -0.06 0.93
outer loop
vertex -6 -12 6
vertex -2 -6 4.9
vertex -6 -6 6.4
endloop
endfacet
facet normal 0.12 -0.05 0.99
outer loop
vertex -2 -12 6.2
vertex 2 -12 5.7
vertex 2 -6 6
endloop
endfacet
facet normal -0.26 0.2 0.94
outer loop
vertex -2 -12 6.2
vertex 2 -6 6
vertex -2 -6 4.9
endloop
endfacet
facet normal -0.15 0.05 0.99
outer loop
vertex 2 -12 5.7
vertex 6 -12 6.3
vertex 6 -6 6
endloop
endfacet
facet normal 0 -0.05 1
outer loop
vertex 2 -12 5.7
vertex 6 -6 6
vertex 2 -6 6
endloop
endfacet
facet normal -0.02 0.13 0.99
outer loop
vertex 6 -12 6.3
vertex 10 -12 6.4
vertex 10 -6 5.6
endloop
endfacet
facet normal 0.1 0.05 0.99
outer loop
vertex 6 -12 6.3
vertex 10 -6 5.6
vertex 6 -6 6
endloop
endfacet
facet normal -0.12 0.02 0.99
outer loop
vertex 10 -12 6.4
vertex 14 -12 6.9
vertex 14 -6 6.8
endloop
endfacet
facet normal -0.29 0.13 0.95
outer loop
vertex 10 -12 6.4
vertex 14 -6 6.8
vertex 10 -6 5.6
endloop
endfacet
facet normal -0.2 0.1 0.98
outer loop
vertex 14 -12 6.9
vertex 18 -12 7.7
vertex 18 -6 7.1
endloop
endfacet
facet normal -0.07 0.02 1
outer loop
vertex 14 -12 6.9
vertex 18 -6 7.1
vertex 14 -6 6.8
endloop
endfacet
facet normal -0.02 0.05 1
outer loop
vertex 18 -12 7.7
vertex 22 -12 7.8
vertex 22 -6 7.5
endloop
endfacet
facet normal -0.1 0.1 0.99
outer loop
vertex 18 -12 7.7
vertex 22 -6 7.5
vertex 18 -6 7.1
endloop
endfacet
facet normal -0.45 -0.04 0.89
outer loop
vertex 22 -12 7.8
vertex 26 -12 9.8
vertex 26 -6 10.1
endloop
endfacet
facet normal -0.54 0.04 0.84
outer loop
vertex 22 -12 7.8
vertex 26 -6 10.1
vertex 22 -6 7.5
endloop
endfacet
facet normal -0.48 0.1 0.87
outer loop
vertex 26 -12 9.8
vertex 30 -12 12
vertex 30 -6 11.3
endloop
endfacet
facet normal -0.29 -0.05 0.96
outer loop
vertex 26 -12 9.8
vertex 30 -6 11.3
vertex 26 -6 10.1
endloop
endfacet
facet normal -0.31 -0.05 0.95
outer loop
vertex 30 -12 12
vertex 34 -12 13.3
vertex 34 -6 13.6
endloop
endfacet
facet normal -0.5 0.1 0.86
outer loop
vertex 30 -12 12
vertex 34 -6 13.6
vertex 30 -6 11.3
endloop
endfacet
facet normal -0.9 0.11 0.43
outer loop
vertex 34 -12 13.3
vertex 38 -12 21.7
vertex 38 -6 20.2
endloop
endfacet
facet normal -0.85 -0.03 0.52
outer loop
vertex 34 -12 13.3
vertex 38 -6 20.2
vertex 34 -6 13.6
endloop
endfacet
facet normal -0.96 0.03 0.26
outer loop
vertex 38 -12 21.7
vertex 42 -12 36.5
vertex 42 -6 35.7
endloop
endfacet
facet normal -0.97 0.06 0.25
outer loop
vertex 38 -12 21.7
vertex 42 -6 35.7
vertex 38 -6 20.2
endloop
endfacet
facet normal -0.38 -0.22 0.9
outer loop
vertex 42 -12 36.5
vertex 46 -12 38.2
vertex 46 -6 39.7
endloop
endfacet
facet normal -0.7 0.09 0.7
outer loop
vertex 42 -12 36.5
vertex 46 -6 39.7
vertex 42 -6 35.7
endloop
endfacet
facet normal 0.99 0 0.13
outer loop
vertex 46 -12 38.2
vertex 50 -12 8.5
vertex 50 -6 8.3
endloop
endfacet
facet normal 0.99 -0.03 0.13
outer loop
vertex 46 -12 38.2
vertex 50 -6 8.3
vertex 46 -6 39.7
endloop
endfacet
facet normal 0.58 -0.09 0.81
outer loop
vertex 50 -12 8.5
vertex 54 -12 5.6
vertex 54 -6 6.3
endloop
endfacet
facet normal 0.45 0.03 0.89
outer loop
vertex 50 -12 8.5
vertex 54 -6 6.3
vertex 50 -6 8.3
endloop
endfacet
facet normal 0.53 0.08 0.84
outer loop
vertex -54 -6 6.9
vertex -50 -6 4.4
vertex -50 0 3.8
endloop
endfacet
facet normal 0.57 0.04 0.82
outer loop
vertex -54 -6 6.9
vertex -50 0 3.8
vertex -54 0 6.6
endloop
endfacet
facet normal -0.12 0.18 0.98
outer loop
vertex -50 -6 4.4
vertex -46 -6 4.9
vertex -46 0 3.8
endloop
endfacet
facet normal 0 0.1 1
outer loop
vertex -50 -6 4.4
vertex -46 0 3.8
vertex -50 0 3.8
endloop
endfacet
facet normal 0.05 0.05 1
outer loop
vertex -46 -6 4.9
vertex -42 -6 4.7
vertex -42 0 4.4
endloop
endfacet
facet normal -0.15 0.18 0.97
outer loop
vertex -46 -6 4.9
vertex -42 0 4.4
vertex -46 0 3.8
endloop
endfacet
facet normal -0.07 0.1 0.99
outer loop
vertex -42 -6 4.7
vertex -38 -6 5
vertex -38 0 4.4
endloop
endfacet
facet normal 0 0.05 1
outer loop
vertex -42 -6 4.7
vertex -38 0 4.4
vertex -42 0 4.4
endloop
endfacet
facet normal 0.28 -0.14 0.95
outer loop
vertex -38 -6 5
vertex -34 -6 3.8
vertex -34 0 4.7
endloop
endfacet
facet normal -0.07 0.1 0.99
outer loop
vertex -38 -6 5
vertex -34 0 4.7
vertex -38 0 4.4
endloop
endfacet
facet normal -0.27 0 0.96
outer loop
vertex -34 -6 3.8
vertex -30 -6 4.9
vertex -30 0 4.9
endloop
endfacet
facet normal -0.05 -0.15 0.99
outer loop
vertex -34 -6 3.8
vertex -30 0 4.9
vertex -34 0 4.7
endloop
endfacet
facet normal -0.12 0.07 0.99
outer loop
vertex -30 -6 4.9
vertex -26 -6 5.4
vertex -26 0 5
endloop
endfacet
facet normal -0.02 0 1
outer loop
vertex -30 -6 4.9
vertex -26 0 5
vertex -30 0 4.9
endloop
endfacet
facet normal 0.05 0 1
outer loop
vertex -26 -6 5.4
vertex -22 -6 5.2
vertex -22 0 5.2
endloop
endfacet
facet normal -0.05 0.07 1
outer loop
vertex -26 -6 5.4
vertex -22 0 5.2
vertex -26 0 5
endloop
endfacet
facet normal 0.07 -0.2 0.98
outer loop
vertex -22 -6 5.2
vertex -18 -6 4.9
vertex -18 0 6.1
endloop
endfacet
facet normal -0.22 0 0.98
outer loop
vertex -22 -6 5.2
vertex -18 0 6.1
vertex -22 0 5.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18 -6 4.9
vertex -14 -6 4.9
vertex -14 0 4.9
endloop
endfacet
facet normal 0.28 -0.19 0.94
outer loop
vertex -18 -6 4.9
vertex -14 0 4.9
vertex -18 0 6.1
endloop
endfacet
facet normal -0.21 0.25 0.94
outer loop
vertex -14 -6 4.9
vertex -10 -6 5.8
vertex -10 0 4.2
endloop
endfacet
facet normal 0.17 -0 0.99
outer loop
vertex -14 -6 4.9
vertex -10 0 4.2
vertex -14 0 4.9
endloop
endfacet
facet normal -0.15 0.18 0.97
outer loop
vertex -10 -6 5.8
vertex -6 -6 6.4
vertex -6 0 5.3
endloop
endfacet
facet normal -0.26 0.25 0.93
outer loop
vertex -10 -6 5.8
vertex -6 0 5.3
vertex -10 0 4.2
endloop
endfacet
facet normal 0.35 -0.02 0.94
outer loop
vertex -6 -6 6.4
vertex -2 -6 4.9
vertex -2 0 5
endloop
endfacet
facet normal 0.07 0.18 0.98
outer loop
vertex -6 -6 6.4
vertex -2 0 5
vertex -6 0 5.3
endloop
endfacet
facet normal -0.27 0 0.96
outer loop
vertex -2 -6 4.9
vertex 2 -6 6
vertex 2 0 6
endloop
endfacet
facet normal -0.24 -0.02 0.97
outer loop
vertex -2 -6 4.9
vertex 2 0 6
vertex -2 0 5
endloop
endfacet
facet normal 0 -0.05 1
outer loop
vertex 2 -6 6
vertex 6 -6 6
vertex 6 0 6.3
endloop
endfacet
facet normal -0.07 0 1
outer loop
vertex 2 -6 6
vertex 6 0 6.3
vertex 2 0 6
endloop
endfacet
facet normal 0.1 -0.13 0.99
outer loop
vertex 6 -6 6
vertex 10 -6 5.6
vertex 10 0 6.4
endloop
endfacet
facet normal -0.02 -0.05 1
outer loop
vertex 6 -6 6
vertex 10 0 6.4
vertex 6 0 6.3
endloop
endfacet
facet normal -0.29 0.02 0.96
outer loop
vertex 10 -6 5.6
vertex 14 -6 6.8
vertex 14 0 6.7
endloop
endfacet
facet normal -0.07 -0.13 0.99
outer loop
vertex 10 -6 5.6
vertex 14 0 6.7
vertex 10 0 6.4
endloop
endfacet
facet normal -0.07 0.02 1
outer loop
vertex 14 -6 6.8
vertex 18 -6 7.1
vertex 18 0 7
endloop
endfacet
facet normal -0.07 0.02 1
outer loop
vertex 14 -6 6.8
vertex 18 0 7
vertex 14 0 6.7
endloop
endfacet
facet normal -0.1 -0.23 0.97
outer loop
vertex 18 -6 7.1
vertex 22 -6 7.5
vertex 22 0 8.9
endloop
endfacet
facet normal -0.43 0.02 0.9
outer loop
vertex 18 -6 7.1
vertex 22 0 8.9
vertex 18 0 7
endloop
endfacet
facet normal -0.54 0.03 0.84
outer loop
vertex 22 -6 7.5
vertex 26 -6 10.1
vertex 26 0 9.9
endloop
endfacet
facet normal -0.24 -0.22 0.95
outer loop
vertex 22 -6 7.5
vertex 26 0 9.9
vertex 22 0 8.9
endloop
endfacet
facet normal -0.28 0.16 0.95
outer loop
vertex 26 -6 10.1
vertex 30 -6 11.3
vertex 30 0 10.3
endloop
endfacet
facet normal -0.1 0.03 0.99
outer loop
vertex 26 -6 10.1
vertex 30 0 10.3
vertex 26 0 9.9
endloop
endfacet
facet normal -0.5 -0.09 0.86
outer loop
vertex 30 -6 11.3
vertex 34 -6 13.6
vertex 34 0 14.2
endloop
endfacet
facet normal -0.69 0.12 0.71
outer loop
vertex 30 -6 11.3
vertex 34 0 14.2
vertex 30 0 10.3
endloop
endfacet
facet normal -0.85 0.07 0.52
outer loop
vertex 34 -6 13.6
vertex 38 -6 20.2
vertex 38 0 19.4
endloop
endfacet
facet normal -0.79 -0.06 0.61
outer loop
vertex 34 -6 13.6
vertex 38 0 19.4
vertex 34 0 14.2
endloop
endfacet
facet normal -0.96 -0.08 0.25
outer loop
vertex 38 -6 20.2
vertex 42 -6 35.7
vertex 42 0 37.7
endloop
endfacet
facet normal -0.98 0.03 0.21
outer loop
vertex 38 -6 20.2
vertex 42 0 37.7
vertex 38 0 19.4
endloop
endfacet
facet normal -0.7 0.16 0.7
outer loop
vertex 42 -6 35.7
vertex 46 -6 39.7
vertex 46 0 38.3
endloop
endfacet
facet normal -0.14 -0.31 0.94
outer loop
vertex 42 -6 35.7
vertex 46 0 38.3
vertex 42 0 37.7
endloop
endfacet
facet normal 0.99 -0.01 0.13
outer loop
vertex 46 -6 39.7
vertex 50 -6 8.3
vertex 50 0 8.7
endloop
endfacet
facet normal 0.99 0.03 0.13
outer loop
vertex 46 -6 39.7
vertex 50 0 8.7
vertex 46 0 38.3
endloop
endfacet
facet normal 0.45 0.04 0.89
outer loop
vertex 50 -6 8.3
vertex 54 -6 6.3
vertex 54 0 6
endloop
endfacet
facet normal 0.56 -0.06 0.83
outer loop
vertex 50 -6 8.3
vertex 54 0 6
vertex 50 0 8.7
endloop
endfacet
facet normal 0.57 0.01 0.82
outer loop
vertex -54 0 6.6
vertex -50 0 3.8
vertex -50 6 3.7
endloop
endfacet
facet normal 0.6 -0.01 0.8
outer loop
vertex -54 0 6.6
vertex -50 6 3.7
vertex -54 6 6.7
endloop
endfacet
facet normal 0 -0.08 1
outer loop
vertex -50 0 3.8
vertex -46 0 3.8
vertex -46 6 4.3
endloop
endfacet
facet normal -0.15 0.02 0.99
outer loop
vertex -50 0 3.8
vertex -46 6 4.3
vertex -50 6 3.7
endloop
endfacet
facet normal -0.15 -0.08 0.99
outer loop
vertex -46 0 3.8
vertex -42 0 4.4
vertex -42 6 4.9
endloop
endfacet
facet normal -0.15 -0.08 0.99
outer loop
vertex -46 0 3.8
vertex -42 6 4.9
vertex -46 6 4.3
endloop
endfacet
facet normal 0 -0.15 0.99
outer loop
vertex -42 0 4.4
vertex -38 0 4.4
vertex -38 6 5.3
endloop
endfacet
facet normal -0.1 -0.08 0.99
outer loop
vertex -42 0 4.4
vertex -38 6 5.3
vertex -42 6 4.9
endloop
endfacet
facet normal -0.07 -0.1 0.99
outer loop
vertex -38 0 4.4
vertex -34 0 4.7
vertex -34 6 5.3
endloop
endfacet
facet normal 0 -0.15 0.99
outer loop
vertex -38 0 4.4
vertex -34 6 5.3
vertex -38 6 5.3
endloop
endfacet
facet normal -0.05 0.05 1
outer loop
vertex -34 0 4.7
vertex -30 0 4.9
vertex -30 6 4.6
endloop
endfacet
facet normal 0.17 -0.1 0.98
outer loop
vertex -34 0 4.7
vertex -30 6 4.6
vertex -34 6 5.3
endloop
endfacet
facet normal -0.02 -0.03 1
outer loop
vertex -30 0 4.9
vertex -26 0 5
vertex -26 6 5.2
endloop
endfacet
facet normal -0.15 0.05 0.99
outer loop
vertex -30 0 4.9
vertex -26 6 5.2
vertex -30 6 4.6
endloop
endfacet
facet normal -0.05 -0.08 1
outer loop
vertex -26 0 5
vertex -22 0 5.2
vertex -22 6 5.7
endloop
endfacet
facet normal -0.12 -0.03 0.99
outer loop
vertex -26 0 5
vertex -22 6 5.7
vertex -26 6 5.2
endloop
endfacet
facet normal -0.22 0.19 0.96
outer loop
vertex -22 0 5.2
vertex -18 0 6.1
vertex -18 6 4.9
endloop
endfacet
facet normal 0.2 -0.08 0.98
outer loop
vertex -22 0 5.2
vertex -18 6 4.9
vertex -22 6 5.7
endloop
endfacet
facet normal 0.29 -0.03 0.96
outer loop
vertex -18 0 6.1
vertex -14 0 4.9
vertex -14 6 5.1
endloop
endfacet
facet normal -0.05 0.2 0.98
outer loop
vertex -18 0 6.1
vertex -14 6 5.1
vertex -18 6 4.9
endloop
endfacet
facet normal 0.17 -0.15 0.97
outer loop
vertex -14 0 4.9
vertex -10 0 4.2
vertex -10 6 5.1
endloop
endfacet
facet normal 0 -0.03 1
outer loop
vertex -14 0 4.9
vertex -10 6 5.1
vertex -14 6 5.1
endloop
endfacet
facet normal -0.27 0.02 0.96
outer loop
vertex -10 0 4.2
vertex -6 0 5.3
vertex -6 6 5.2
endloop
endfacet
facet normal -0.02 -0.15 0.99
outer loop
vertex -10 0 4.2
vertex -6 6 5.2
vertex -10 6 5.1
endloop
endfacet
facet normal 0.07 -0.03 1
outer loop
vertex -6 0 5.3
vertex -2 0 5
vertex -2 6 5.2
endloop
endfacet
facet normal 0 0.02 1
outer loop
vertex -6 0 5.3
vertex -2 6 5.2
vertex -6 6 5.2
endloop
endfacet
facet normal -0.24 0.11 0.96
outer loop
vertex -2 0 5
vertex 2 0 6
vertex 2 6 5.3
endloop
endfacet
facet normal -0.02 -0.03 1
outer loop
vertex -2 0 5
vertex 2 6 5.3
vertex -2 6 5.2
endloop
endfacet
facet normal -0.07 -0.1 0.99
outer loop
vertex 2 0 6
vertex 6 0 6.3
vertex 6 6 6.9
endloop
endfacet
facet normal -0.37 0.11 0.92
outer loop
vertex 2 0 6
vertex 6 6 6.9
vertex 2 6 5.3
endloop
endfacet
facet normal -0.02 0.1 0.99
outer loop
vertex 6 0 6.3
vertex 10 0 6.4
vertex 10 6 5.8
endloop
endfacet
facet normal 0.26 -0.1 0.96
outer loop
vertex 6 0 6.3
vertex 10 6 5.8
vertex 6 6 6.9
endloop
endfacet
facet normal -0.07 0 1
outer loop
vertex 10 0 6.4
vertex 14 0 6.7
vertex 14 6 6.7
endloop
endfacet
facet normal -0.22 0.1 0.97
outer loop
vertex 10 0 6.4
vertex 14 6 6.7
vertex 10 6 5.8
endloop
endfacet
facet normal -0.07 -0.07 1
outer loop
vertex 14 0 6.7
vertex 18 0 7
vertex 18 6 7.4
endloop
endfacet
facet normal -0.17 0 0.99
outer loop
vertex 14 0 6.7
vertex 18 6 7.4
vertex 14 6 6.7
endloop
endfacet
facet normal -0.43 0.09 0.9
outer loop
vertex 18 0 7
vertex 22 0 8.9
vertex 22 6 8.3
endloop
endfacet
facet normal -0.22 -0.06 0.97
outer loop
vertex 18 0 7
vertex 22 6 8.3
vertex 18 6 7.4
endloop
endfacet
facet normal -0.23 0.29 0.93
outer loop
vertex 22 0 8.9
vertex 26 0 9.9
vertex 26 6 8
endloop
endfacet
facet normal 0.07 0.1 0.99
outer loop
vertex 22 0 8.9
vertex 26 6 8
vertex 22 6 8.3
endloop
endfacet
facet normal -0.1 0.02 0.99
outer loop
vertex 26 0 9.9
vertex 30 0 10.3
vertex 30 6 10.2
endloop
endfacet
facet normal -0.46 0.27 0.84
outer loop
vertex 26 0 9.9
vertex 30 6 10.2
vertex 26 6 8
endloop
endfacet
facet normal -0.69 0.15 0.71
outer loop
vertex 30 0 10.3
vertex 34 0 14.2
vertex 34 6 12.9
endloop
endfacet
facet normal -0.56 0.01 0.83
outer loop
vertex 30 0 10.3
vertex 34 6 12.9
vertex 30 6 10.2
endloop
endfacet
facet normal -0.78 0.17 0.6
outer loop
vertex 34 0 14.2
vertex 38 0 19.4
vertex 38 6 17.7
endloop
endfacet
facet normal -0.76 0.14 0.63
outer loop
vertex 34 0 14.2
vertex 38 6 17.7
vertex 34 6 12.9
endloop
endfacet
facet normal -0.97 0.1 0.21
outer loop
vertex 38 0 19.4
vertex 42 0 37.7
vertex 42 6 34.9
endloop
endfacet
facet normal -0.97 0.06 0.23
outer loop
vertex 38 0 19.4
vertex 42 6 34.9
vertex 38 6 17.7
endloop
endfacet
facet normal -0.13 -0.49 0.86
outer loop
vertex 42 0 37.7
vertex 46 0 38.3
vertex 46 6 41.7
endloop
endfacet
facet normal -0.84 0.23 0.49
outer loop
vertex 42 0 37.7
vertex 46 6 41.7
vertex 42 6 34.9
endloop
endfacet
facet normal 0.99 -0.06 0.13
outer loop
vertex 46 0 38.3
vertex 50 0 8.7
vertex 50 6 11.2
endloop
endfacet
facet normal 0.99 -0.07 0.13
outer loop
vertex 46 0 38.3
vertex 50 6 11.2
vertex 46 6 41.7
endloop
endfacet
facet normal 0.56 0.12 0.82
outer loop
vertex 50 0 8.7
vertex 54 0 6
vertex 54 6 5.1
endloop
endfacet
facet normal 0.82 -0.22 0.53
outer loop
vertex 50 0 8.7
vertex 54 6 5.1
vertex 50 6 11.2
endloop
endfacet
facet normal 0.6 -0.12 0.79
outer loop
vertex -54 6 6.7
vertex -50 6 3.7
vertex -50 12 4.6
endloop
endfacet
facet normal 0.5 -0.03 0.87
outer loop
vertex -54 6 6.7
vertex -50 12 4.6
vertex -54 12 6.9
endloop
endfacet
facet normal -0.15 -0.05 0.99
outer loop
vertex -50 6 3.7
vertex -46 6 4.3
vertex -46 12 4.6
endloop
endfacet
facet normal 0 -0.15 0.99
outer loop
vertex -50 6 3.7
vertex -46 12 4.6
vertex -50 12 4.6
endloop
endfacet
facet normal -0.15 0.13 0.98
outer loop
vertex -46 6 4.3
vertex -42 6 4.9
vertex -42 12 4.1
endloop
endfacet
facet normal 0.12 -0.05 0.99
outer loop
vertex -46 6 4.3
vertex -42 12 4.1
vertex -46 12 4.6
endloop
endfacet
facet normal -0.1 -0.02 0.99
outer loop
vertex -42 6 4.9
vertex -38 6 5.3
vertex -38 12 5.4
endloop
endfacet
facet normal -0.31 0.13 0.94
outer loop
vertex -42 6 4.9
vertex -38 12 5.4
vertex -42 12 4.1
endloop
endfacet
facet normal -0 0.05 1
outer loop
vertex -38 6 5.3
vertex -34 6 5.3
vertex -34 12 5
endloop
endfacet
facet normal 0.1 -0.02 0.99
outer loop
vertex -38 6 5.3
vertex -34 12 5
vertex -38 12 5.4
endloop
endfacet
facet normal 0.17 0 0.99
outer loop
vertex -34 6 5.3
vertex -30 6 4.6
vertex -30 12 4.6
endloop
endfacet
facet normal 0.1 0.05 0.99
outer loop
vertex -34 6 5.3
vertex -30 12 4.6
vertex -34 12 5
endloop
endfacet
facet normal -0.15 0.02 0.99
outer loop
vertex -30 6 4.6
vertex -26 6 5.2
vertex -26 12 5.1
endloop
endfacet
facet normal -0.12 0 0.99
outer loop
vertex -30 6 4.6
vertex -26 12 5.1
vertex -30 12 4.6
endloop
endfacet
facet normal -0.12 0.21 0.97
outer loop
vertex -26 6 5.2
vertex -22 6 5.7
vertex -22 12 4.4
endloop
endfacet
facet normal 0.17 0.02 0.98
outer loop
vertex -26 6 5.2
vertex -22 12 4.4
vertex -26 12 5.1
endloop
endfacet
facet normal 0.19 0.13 0.97
outer loop
vertex -22 6 5.7
vertex -18 6 4.9
vertex -18 12 4.1
endloop
endfacet
facet normal 0.07 0.21 0.97
outer loop
vertex -22 6 5.7
vertex -18 12 4.1
vertex -22 12 4.4
endloop
endfacet
facet normal -0.05 0 1
outer loop
vertex -18 6 4.9
vertex -14 6 5.1
vertex -14 12 5.1
endloop
endfacet
facet normal -0.24 0.13 0.96
outer loop
vertex -18 6 4.9
vertex -14 12 5.1
vertex -18 12 4.1
endloop
endfacet
facet normal -0 0.08 1
outer loop
vertex -14 6 5.1
vertex -10 6 5.1
vertex -10 12 4.6
endloop
endfacet
facet normal 0.12 -0 0.99
outer loop
vertex -14 6 5.1
vertex -10 12 4.6
vertex -14 12 5.1
endloop
endfacet
facet normal -0.02 0.02 1
outer loop
vertex -10 6 5.1
vertex -6 6 5.2
vertex -6 12 5.1
endloop
endfacet
facet normal -0.12 0.08 0.99
outer loop
vertex -10 6 5.1
vertex -6 12 5.1
vertex -10 12 4.6
endloop
endfacet
facet normal 0 -0.05 1
outer loop
vertex -6 6 5.2
vertex -2 6 5.2
vertex -2 12 5.5
endloop
endfacet
facet normal -0.1 0.02 0.99
outer loop
vertex -6 6 5.2
vertex -2 12 5.5
vertex -6 12 5.1
endloop
endfacet
facet normal -0.02 0 1
outer loop
vertex -2 6 5.2
vertex 2 6 5.3
vertex 2 12 5.3
endloop
endfacet
facet normal 0.05 -0.05 1
outer loop
vertex -2 6 5.2
vertex 2 12 5.3
vertex -2 12 5.5
endloop
endfacet
facet normal -0.36 0.23 0.9
outer loop
vertex 2 6 5.3
vertex 6 6 6.9
vertex 6 12 5.4
endloop
endfacet
facet normal -0.02 0 1
outer loop
vertex 2 6 5.3
vertex 6 12 5.4
vertex 2 12 5.3
endloop
endfacet
facet normal 0.26 -0.08 0.96
outer loop
vertex 6 6 6.9
vertex 10 6 5.8
vertex 10 12 6.3
endloop
endfacet
facet normal -0.21 0.24 0.95
outer loop
vertex 6 6 6.9
vertex 10 12 6.3
vertex 6 12 5.4
endloop
endfacet
facet normal -0.22 -0.13 0.97
outer loop
vertex 10 6 5.8
vertex 14 6 6.7
vertex 14 12 7.5
endloop
endfacet
facet normal -0.29 -0.08 0.95
outer loop
vertex 10 6 5.8
vertex 14 12 7.5
vertex 10 12 6.3
endloop
endfacet
facet normal -0.17 -0.13 0.98
outer loop
vertex 14 6 6.7
vertex 18 6 7.4
vertex 18 12 8.2
endloop
endfacet
facet normal -0.17 -0.13 0.98
outer loop
vertex 14 6 6.7
vertex 18 12 8.2
vertex 14 12 7.5
endloop
endfacet
facet normal -0.22 -0.08 0.97
outer loop
vertex 18 6 7.4
vertex 22 6 8.3
vertex 22 12 8.8
endloop
endfacet
facet normal -0.15 -0.13 0.98
outer loop
vertex 18 6 7.4
vertex 22 12 8.8
vertex 18 12 8.2
endloop
endfacet
facet normal 0.07 -0.2 0.98
outer loop
vertex 22 6 8.3
vertex 26 6 8
vertex 26 12 9.2
endloop
endfacet
facet normal -0.1 -0.08 0.99
outer loop
vertex 22 6 8.3
vertex 26 12 9.2
vertex 22 12 8.8
endloop
endfacet
facet normal -0.48 -0.04 0.88
outer loop
vertex 26 6 8
vertex 30 6 10.2
vertex 30 12 10.5
endloop
endfacet
facet normal -0.3 -0.19 0.93
outer loop
vertex 26 6 8
vertex 30 12 10.5
vertex 26 12 9.2
endloop
endfacet
facet normal -0.56 -0.06 0.83
outer loop
vertex 30 6 10.2
vertex 34 6 12.9
vertex 34 12 13.3
endloop
endfacet
facet normal -0.57 -0.04 0.82
outer loop
vertex 30 6 10.2
vertex 34 12 13.3
vertex 30 12 10.5
endloop
endfacet
facet normal -0.77 0 0.64
outer loop
vertex 34 6 12.9
vertex 38 6 17.7
vertex 38 12 17.7
endloop
endfacet
facet normal -0.74 -0.04 0.67
outer loop
vertex 34 6 12.9
vertex 38 12 17.7
vertex 34 12 13.3
endloop
endfacet
facet normal -0.96 -0.19 0.22
outer loop
vertex 38 6 17.7
vertex 42 6 34.9
vertex 42 12 40.1
endloop
endfacet
facet normal -0.98 0 0.18
outer loop
vertex 38 6 17.7
vertex 42 12 40.1
vertex 38 12 17.7
endloop
endfacet
facet normal -0.8 0.37 0.47
outer loop
vertex 42 6 34.9
vertex 46 6 41.7
vertex 46 12 37
endloop
endfacet
facet normal 0.51 -0.57 0.65
outer loop
vertex 42 6 34.9
vertex 46 12 37
vertex 42 12 40.1
endloop
endfacet
facet normal 0.99 0.08 0.13
outer loop
vertex 46 6 41.7
vertex 50 6 11.2
vertex 50 12 7.5
endloop
endfacet
facet normal 0.99 0.1 0.13
outer loop
vertex 46 6 41.7
vertex 50 12 7.5
vertex 46 12 37
endloop
endfacet
facet normal 0.84 0.05 0.55
outer loop
vertex 50 6 11.2
vertex 54 6 5.1
vertex 54 12 4.6
endloop
endfacet
facet normal 0.53 0.45 0.72
outer loop
vertex 50 6 11.2
vertex 54 12 4.6
vertex 50 12 7.5
endloop
endfacet
facet normal 0.5 -0.03 0.87
outer loop
vertex -54 12 6.9
vertex -50 12 4.6
vertex -50 18 4.8
endloop
endfacet
facet normal 0.46 -0 0.89
outer loop
vertex -54 12 6.9
vertex -50 18 4.8
vertex -54 18 6.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50 12 4.6
vertex -46 12 4.6
vertex -46 18 4.6
endloop
endfacet
facet normal 0.05 -0.03 1
outer loop
vertex -50 12 4.6
vertex -46 18 4.6
vertex -50 18 4.8
endloop
endfacet
facet normal 0.12 -0.11 0.99
outer loop
vertex -46 12 4.6
vertex -42 12 4.1
vertex -42 18 4.8
endloop
endfacet
facet normal -0.05 0 1
outer loop
vertex -46 12 4.6
vertex -42 18 4.8
vertex -46 18 4.6
endloop
endfacet
facet normal -0.31 0.16 0.94
outer loop
vertex -42 12 4.1
vertex -38 12 5.4
vertex -38 18 4.4
endloop
endfacet
facet normal 0.1 -0.12 0.99
outer loop
vertex -42 12 4.1
vertex -38 18 4.4
vertex -42 18 4.8
endloop
endfacet
facet normal 0.1 -0.07 0.99
outer loop
vertex -38 12 5.4
vertex -34 12 5
vertex -34 18 5.4
endloop
endfacet
facet normal -0.24 0.16 0.96
outer loop
vertex -38 12 5.4
vertex -34 18 5.4
vertex -38 18 4.4
endloop
endfacet
facet normal 0.1 0 1
outer loop
vertex -34 12 5
vertex -30 12 4.6
vertex -30 18 4.6
endloop
endfacet
facet normal 0.2 -0.07 0.98
outer loop
vertex -34 12 5
vertex -30 18 4.6
vertex -34 18 5.4
endloop
endfacet
facet normal -0.12 0.21 0.97
outer loop
vertex -30 12 4.6
vertex -26 12 5.1
vertex -26 18 3.8
endloop
endfacet
facet normal 0.2 -0 0.98
outer loop
vertex -30 12 4.6
vertex -26 18 3.8
vertex -30 18 4.6
endloop
endfacet
facet normal 0.17 -0.03 0.98
outer loop
vertex -26 12 5.1
vertex -22 12 4.4
vertex -22 18 4.6
endloop
endfacet
facet normal -0.19 0.21 0.96
outer loop
vertex -26 12 5.1
vertex -22 18 4.6
vertex -26 18 3.8
endloop
endfacet
facet normal 0.07 0 1
outer loop
vertex -22 12 4.4
vertex -18 12 4.1
vertex -18 18 4.1
endloop
endfacet
facet normal 0.12 -0.03 0.99
outer loop
vertex -22 12 4.4
vertex -18 18 4.1
vertex -22 18 4.6
endloop
endfacet
facet normal -0.24 0.03 0.97
outer loop
vertex -18 12 4.1
vertex -14 12 5.1
vertex -14 18 4.9
endloop
endfacet
facet normal -0.2 0 0.98
outer loop
vertex -18 12 4.1
vertex -14 18 4.9
vertex -18 18 4.1
endloop
endfacet
facet normal 0.12 -0.05 0.99
outer loop
vertex -14 12 5.1
vertex -10 12 4.6
vertex -10 18 4.9
endloop
endfacet
facet normal 0 0.03 1
outer loop
vertex -14 12 5.1
vertex -10 18 4.9
vertex -14 18 4.9
endloop
endfacet
facet normal -0.12 -0.1 0.99
outer loop
vertex -10 12 4.6
vertex -6 12 5.1
vertex -6 18 5.7
endloop
endfacet
facet normal -0.2 -0.05 0.98
outer loop
vertex -10 12 4.6
vertex -6 18 5.7
vertex -10 18 4.9
endloop
endfacet
facet normal -0.1 0.1 0.99
outer loop
vertex -6 12 5.1
vertex -2 12 5.5
vertex -2 18 4.9
endloop
endfacet
facet normal 0.2 -0.1 0.98
outer loop
vertex -6 12 5.1
vertex -2 18 4.9
vertex -6 18 5.7
endloop
endfacet
facet normal 0.05 0.07 1
outer loop
vertex -2 12 5.5
vertex 2 12 5.3
vertex 2 18 4.9
endloop
endfacet
facet normal 0 0.1 1
outer loop
vertex -2 12 5.5
vertex 2 18 4.9
vertex -2 18 4.9
endloop
endfacet
facet normal -0.02 -0.1 0.99
outer loop
vertex 2 12 5.3
vertex 6 12 5.4
vertex 6 18 6
endloop
endfacet
facet normal -0.26 0.06 0.96
outer loop
vertex 2 12 5.3
vertex 6 18 6
vertex 2 18 4.9
endloop
endfacet
facet normal -0.22 -0.08 0.97
outer loop
vertex 6 12 5.4
vertex 10 12 6.3
vertex 10 18 6.8
endloop
endfacet
facet normal -0.2 -0.1 0.98
outer loop
vertex 6 12 5.4
vertex 10 18 6.8
vertex 6 18 6
endloop
endfacet
facet normal -0.29 0.02 0.96
outer loop
vertex 10 12 6.3
vertex 14 12 7.5
vertex 14 18 7.4
endloop
endfacet
facet normal -0.15 -0.08 0.99
outer loop
vertex 10 12 6.3
vertex 14 18 7.4
vertex 10 18 6.8
endloop
endfacet
facet normal -0.17 0.03 0.98
outer loop
vertex 14 12 7.5
vertex 18 12 8.2
vertex 18 18 8
endloop
endfacet
facet normal -0.15 0.02 0.99
outer loop
vertex 14 12 7.5
vertex 18 18 8
vertex 14 18 7.4
endloop
endfacet
facet normal -0.15 0.08 0.99
outer loop
vertex 18 12 8.2
vertex 22 12 8.8
vertex 22 18 8.3
endloop
endfacet
facet normal -0.07 0.03 1
outer loop
vertex 18 12 8.2
vertex 22 18 8.3
vertex 18 18 8
endloop
endfacet
facet normal -0.1 -0.1 0.99
outer loop
vertex 22 12 8.8
vertex 26 12 9.2
vertex 26 18 9.8
endloop
endfacet
facet normal -0.35 0.08 0.93
outer loop
vertex 22 12 8.8
vertex 26 18 9.8
vertex 22 18 8.3
endloop
endfacet
facet normal -0.31 0.05 0.95
outer loop
vertex 26 12 9.2
vertex 30 12 10.5
vertex 30 18 10.2
endloop
endfacet
facet normal -0.1 -0.1 0.99
outer loop
vertex 26 12 9.2
vertex 30 18 10.2
vertex 26 18 9.8
endloop
endfacet
facet normal -0.57 0.01 0.82
outer loop
vertex 30 12 10.5
vertex 34 12 13.3
vertex 34 18 13.2
endloop
endfacet
facet normal -0.6 0.04 0.8
outer loop
vertex 30 12 10.5
vertex 34 18 13.2
vertex 30 18 10.2
endloop
endfacet
facet normal -0.74 0.01 0.67
outer loop
vertex 34 12 13.3
vertex 38 12 17.7
vertex 38 18 17.6
endloop
endfacet
facet normal -0.74 0.01 0.67
outer loop
vertex 34 12 13.3
vertex 38 18 17.6
vertex 34 18 13.2
endloop
endfacet
facet normal -0.98 0.12 0.17
outer loop
vertex 38 12 17.7
vertex 42 12 40.1
vertex 42 18 35.8
endloop
endfacet
facet normal -0.98 0 0.21
outer loop
vertex 38 12 17.7
vertex 42 18 35.8
vertex 38 18 17.6
endloop
endfacet
facet normal 0.54 -0.48 0.69
outer loop
vertex 42 12 40.1
vertex 46 12 37
vertex 46 18 41.2
endloop
endfacet
facet normal -0.74 0.39 0.55
outer loop
vertex 42 12 40.1
vertex 46 18 41.2
vertex 42 18 35.8
endloop
endfacet
facet normal 0.99 -0.02 0.13
outer loop
vertex 46 12 37
vertex 50 12 7.5
vertex 50 18 8.4
endloop
endfacet
facet normal 0.99 -0.08 0.12
outer loop
vertex 46 12 37
vertex 50 18 8.4
vertex 46 18 41.2
endloop
endfacet
facet normal 0.59 -0.04 0.81
outer loop
vertex 50 12 7.5
vertex 54 12 4.6
vertex 54 18 4.9
endloop
endfacet
facet normal 0.65 -0.11 0.75
outer loop
vertex 50 12 7.5
vertex 54 18 4.9
vertex 50 18 8.4
endloop
endfacet
facet normal 0.46 0.15 0.88
outer loop
vertex -54 18 6.9
vertex -50 18 4.8
vertex -50 24 3.8
endloop
endfacet
facet normal 0.62 -0.01 0.78
outer loop
vertex -54 18 6.9
vertex -50 24 3.8
vertex -54 24 7
endloop
endfacet
facet normal 0.05 -0.05 1
outer loop
vertex -50 18 4.8
vertex -46 18 4.6
vertex -46 24 4.9
endloop
endfacet
facet normal -0.26 0.16 0.95
outer loop
vertex -50 18 4.8
vertex -46 24 4.9
vertex -50 24 3.8
endloop
endfacet
facet normal -0.05 0.08 1
outer loop
vertex -46 18 4.6
vertex -42 18 4.8
vertex -42 24 4.3
endloop
endfacet
facet normal 0.15 -0.05 0.99
outer loop
vertex -46 18 4.6
vertex -42 24 4.3
vertex -46 24 4.9
endloop
endfacet
facet normal 0.1 -0.05 0.99
outer loop
vertex -42 18 4.8
vertex -38 18 4.4
vertex -38 24 4.7
endloop
endfacet
facet normal -0.1 0.08 0.99
outer loop
vertex -42 18 4.8
vertex -38 24 4.7
vertex -42 24 4.3
endloop
endfacet
facet normal -0.24 0.14 0.96
outer loop
vertex -38 18 4.4
vertex -34 18 5.4
vertex -34 24 4.5
endloop
endfacet
facet normal 0.05 -0.05 1
outer loop
vertex -38 18 4.4
vertex -34 24 4.5
vertex -38 24 4.7
endloop
endfacet
facet normal 0.2 0.08 0.98
outer loop
vertex -34 18 5.4
vertex -30 18 4.6
vertex -30 24 4.1
endloop
endfacet
facet normal 0.1 0.15 0.98
outer loop
vertex -34 18 5.4
vertex -30 24 4.1
vertex -34 24 4.5
endloop
endfacet
facet normal 0.19 -0.11 0.97
outer loop
vertex -30 18 4.6
vertex -26 18 3.8
vertex -26 24 4.5
endloop
endfacet
facet normal -0.1 0.08 0.99
outer loop
vertex -30 18 4.6
vertex -26 24 4.5
vertex -30 24 4.1
endloop
endfacet
facet normal -0.2 0.05 0.98
outer loop
vertex -26 18 3.8
vertex -22 18 4.6
vertex -22 24 4.3
endloop
endfacet
facet normal 0.05 -0.12 0.99
outer loop
vertex -26 18 3.8
vertex -22 24 4.3
vertex -26 24 4.5
endloop
endfacet
facet normal 0.12 -0.03 0.99
outer loop
vertex -22 18 4.6
vertex -18 18 4.1
vertex -18 24 4.3
endloop
endfacet
facet normal 0 0.05 1
outer loop
vertex -22 18 4.6
vertex -18 24 4.3
vertex -22 24 4.3
endloop
endfacet
facet normal -0.2 -0.07 0.98
outer loop
vertex -18 18 4.1
vertex -14 18 4.9
vertex -14 24 5.3
endloop
endfacet
facet normal -0.24 -0.03 0.97
outer loop
vertex -18 18 4.1
vertex -14 24 5.3
vertex -18 24 4.3
endloop
endfacet
facet normal 0 -0.02 1
outer loop
vertex -14 18 4.9
vertex -10 18 4.9
vertex -10 24 5
endloop
endfacet
facet normal 0.07 -0.07 1
outer loop
vertex -14 18 4.9
vertex -10 24 5
vertex -14 24 5.3
endloop
endfacet
facet normal -0.2 0.08 0.98
outer loop
vertex -10 18 4.9
vertex -6 18 5.7
vertex -6 24 5.2
endloop
endfacet
facet normal -0.05 -0.02 1
outer loop
vertex -10 18 4.9
vertex -6 24 5.2
vertex -10 24 5
endloop
endfacet
facet normal 0.2 -0.1 0.98
outer loop
vertex -6 18 5.7
vertex -2 18 4.9
vertex -2 24 5.5
endloop
endfacet
facet normal -0.07 0.08 0.99
outer loop
vertex -6 18 5.7
vertex -2 24 5.5
vertex -6 24 5.2
endloop
endfacet
facet normal 0 -0.12 0.99
outer loop
vertex -2 18 4.9
vertex 2 18 4.9
vertex 2 24 5.6
endloop
endfacet
facet normal -0.02 -0.1 0.99
outer loop
vertex -2 18 4.9
vertex 2 24 5.6
vertex -2 24 5.5
endloop
endfacet
facet normal -0.26 0.1 0.96
outer loop
vertex 2 18 4.9
vertex 6 18 6
vertex 6 24 5.4
endloop
endfacet
facet normal 0.05 -0.12 0.99
outer loop
vertex 2 18 4.9
vertex 6 24 5.4
vertex 2 24 5.6
endloop
endfacet
facet normal -0.2 -0.03 0.98
outer loop
vertex 6 18 6
vertex 10 18 6.8
vertex 10 24 7
endloop
endfacet
facet normal -0.37 0.09 0.92
outer loop
vertex 6 18 6
vertex 10 24 7
vertex 6 24 5.4
endloop
endfacet
facet normal -0.15 -0.02 0.99
outer loop
vertex 10 18 6.8
vertex 14 18 7.4
vertex 14 24 7.5
endloop
endfacet
facet normal -0.12 -0.03 0.99
outer loop
vertex 10 18 6.8
vertex 14 24 7.5
vertex 10 24 7
endloop
endfacet
facet normal -0.15 -0.16 0.98
outer loop
vertex 14 18 7.4
vertex 18 18 8
vertex 18 24 9
endloop
endfacet
facet normal -0.35 -0.02 0.94
outer loop
vertex 14 18 7.4
vertex 18 24 9
vertex 14 24 7.5
endloop
endfacet
facet normal -0.07 -0.08 0.99
outer loop
vertex 18 18 8
vertex 22 18 8.3
vertex 22 24 8.8
endloop
endfacet
facet normal 0.05 -0.16 0.99
outer loop
vertex 18 18 8
vertex 22 24 8.8
vertex 18 24 9
endloop
endfacet
facet normal -0.35 0 0.94
outer loop
vertex 22 18 8.3
vertex 26 18 9.8
vertex 26 24 9.8
endloop
endfacet
facet normal -0.24 -0.08 0.97
outer loop
vertex 22 18 8.3
vertex 26 24 9.8
vertex 22 24 8.8
endloop
endfacet
facet normal -0.1 0.12 0.99
outer loop
vertex 26 18 9.8
vertex 30 18 10.2
vertex 30 24 9.5
endloop
endfacet
facet normal 0.07 -0 1
outer loop
vertex 26 18 9.8
vertex 30 24 9.5
vertex 26 24 9.8
endloop
endfacet
facet normal -0.59 0.13 0.79
outer loop
vertex 30 18 10.2
vertex 34 18 13.2
vertex 34 24 12.2
endloop
endfacet
facet normal -0.56 0.1 0.83
outer loop
vertex 30 18 10.2
vertex 34 24 12.2
vertex 30 24 9.5
endloop
endfacet
facet normal -0.73 0.2 0.66
outer loop
vertex 34 18 13.2
vertex 38 18 17.6
vertex 38 24 15.8
endloop
endfacet
facet normal -0.66 0.12 0.74
outer loop
vertex 34 18 13.2
vertex 38 24 15.8
vertex 34 24 12.2
endloop
endfacet
facet normal -0.98 0.02 0.21
outer loop
vertex 38 18 17.6
vertex 42 18 35.8
vertex 42 24 35.3
endloop
endfacet
facet normal -0.98 0.06 0.2
outer loop
vertex 38 18 17.6
vertex 42 24 35.3
vertex 38 24 15.8
endloop
endfacet
facet normal -0.8 -0.09 0.59
outer loop
vertex 42 18 35.8
vertex 46 18 41.2
vertex 46 24 42.1
endloop
endfacet
facet normal -0.86 0.04 0.51
outer loop
vertex 42 18 35.8
vertex 46 24 42.1
vertex 42 24 35.3
endloop
endfacet
facet normal 0.99 -0.03 0.12
outer loop
vertex 46 18 41.2
vertex 50 18 8.4
vertex 50 24 9.7
endloop
endfacet
facet normal 0.99 -0.02 0.12
outer loop
vertex 46 18 41.2
vertex 50 24 9.7
vertex 46 24 42.1
endloop
endfacet
facet normal 0.66 -0.05 0.75
outer loop
vertex 50 18 8.4
vertex 54 18 4.9
vertex 54 24 5.3
endloop
endfacet
facet normal 0.73 -0.14 0.67
outer loop
vertex 50 18 8.4
vertex 54 24 5.3
vertex 50 24 9.7
endloop
endfacet
facet normal 0.62 0 0.78
outer loop
vertex -54 24 7
vertex -50 24 3.8
vertex -50 30 3.8
endloop
endfacet
facet normal 0.68 -0.06 0.73
outer loop
vertex -54 24 7
vertex -50 30 3.8
vertex -54 30 7.5
endloop
endfacet
facet normal -0.27 -0.03 0.96
outer loop
vertex -50 24 3.8
vertex -46 24 4.9
vertex -46 30 5.1
endloop
endfacet
facet normal -0.31 0 0.95
outer loop
vertex -50 24 3.8
vertex -46 30 5.1
vertex -50 30 3.8
endloop
endfacet
facet normal 0.15 0.03 0.99
outer loop
vertex -46 24 4.9
vertex -42 24 4.3
vertex -42 30 4.1
endloop
endfacet
facet normal 0.24 -0.03 0.97
outer loop
vertex -46 24 4.9
vertex -42 30 4.1
vertex -46 30 5.1
endloop
endfacet
facet normal -0.1 0.05 0.99
outer loop
vertex -42 24 4.3
vertex -38 24 4.7
vertex -38 30 4.4
endloop
endfacet
facet normal -0.07 0.03 1
outer loop
vertex -42 24 4.3
vertex -38 30 4.4
vertex -42 30 4.1
endloop
endfacet
facet normal 0.05 0.02 1
outer loop
vertex -38 24 4.7
vertex -34 24 4.5
vertex -34 30 4.4
endloop
endfacet
facet normal 0 0.05 1
outer loop
vertex -38 24 4.7
vertex -34 30 4.4
vertex -38 30 4.4
endloop
endfacet
facet normal 0.1 -0.08 0.99
outer loop
vertex -34 24 4.5
vertex -30 24 4.1
vertex -30 30 4.6
endloop
endfacet
facet normal -0.05 0.02 1
outer loop
vertex -34 24 4.5
vertex -30 30 4.6
vertex -34 30 4.4
endloop
endfacet
facet normal -0.1 -0.08 0.99
outer loop
vertex -30 24 4.1
vertex -26 24 4.5
vertex -26 30 5
endloop
endfacet
facet normal -0.1 -0.08 0.99
outer loop
vertex -30 24 4.1
vertex -26 30 5
vertex -30 30 4.6
endloop
endfacet
facet normal 0.05 -0.29 0.96
outer loop
vertex -26 24 4.5
vertex -22 24 4.3
vertex -22 30 6.1
endloop
endfacet
facet normal -0.26 -0.08 0.96
outer loop
vertex -26 24 4.5
vertex -22 30 6.1
vertex -26 30 5
endloop
endfacet
facet normal -0 0.03 1
outer loop
vertex -22 24 4.3
vertex -18 24 4.3
vertex -18 30 4.1
endloop
endfacet
facet normal 0.43 -0.26 0.86
outer loop
vertex -22 24 4.3
vertex -18 30 4.1
vertex -22 30 6.1
endloop
endfacet
facet normal -0.24 0.05 0.97
outer loop
vertex -18 24 4.3
vertex -14 24 5.3
vertex -14 30 5
endloop
endfacet
facet normal -0.22 0.03 0.98
outer loop
vertex -18 24 4.3
vertex -14 30 5
vertex -18 30 4.1
endloop
endfacet
facet normal 0.07 -0.12 0.99
outer loop
vertex -14 24 5.3
vertex -10 24 5
vertex -10 30 5.7
endloop
endfacet
facet normal -0.17 0.05 0.98
outer loop
vertex -14 24 5.3
vertex -10 30 5.7
vertex -14 30 5
endloop
endfacet
facet normal -0.05 0.1 0.99
outer loop
vertex -10 24 5
vertex -6 24 5.2
vertex -6 30 4.6
endloop
endfacet
facet normal 0.26 -0.11 0.96
outer loop
vertex -10 24 5
vertex -6 30 4.6
vertex -10 30 5.7
endloop
endfacet
facet normal -0.07 -0.07 1
outer loop
vertex -6 24 5.2
vertex -2 24 5.5
vertex -2 30 5.9
endloop
endfacet
facet normal -0.31 0.09 0.95
outer loop
vertex -6 24 5.2
vertex -2 30 5.9
vertex -6 30 4.6
endloop
endfacet
facet normal -0.02 -0.02 1
outer loop
vertex -2 24 5.5
vertex 2 24 5.6
vertex 2 30 5.7
endloop
endfacet
facet normal 0.05 -0.07 1
outer loop
vertex -2 24 5.5
vertex 2 30 5.7
vertex -2 30 5.9
endloop
endfacet
facet normal 0.05 -0.21 0.98
outer loop
vertex 2 24 5.6
vertex 6 24 5.4
vertex 6 30 6.7
endloop
endfacet
facet normal -0.24 -0.02 0.97
outer loop
vertex 2 24 5.6
vertex 6 30 6.7
vertex 2 30 5.7
endloop
endfacet
facet normal -0.37 0.09 0.92
outer loop
vertex 6 24 5.4
vertex 10 24 7
vertex 10 30 6.4
endloop
endfacet
facet normal 0.07 -0.21 0.97
outer loop
vertex 6 24 5.4
vertex 10 30 6.4
vertex 6 30 6.7
endloop
endfacet
facet normal -0.12 -0.03 0.99
outer loop
vertex 10 24 7
vertex 14 24 7.5
vertex 14 30 7.7
endloop
endfacet
facet normal -0.31 0.09 0.95
outer loop
vertex 10 24 7
vertex 14 30 7.7
vertex 10 30 6.4
endloop
endfacet
facet normal -0.35 0.12 0.93
outer loop
vertex 14 24 7.5
vertex 18 24 9
vertex 18 30 8.2
endloop
endfacet
facet normal -0.12 -0.03 0.99
outer loop
vertex 14 24 7.5
vertex 18 30 8.2
vertex 14 30 7.7
endloop
endfacet
facet normal 0.05 -0.08 1
outer loop
vertex 18 24 9
vertex 22 24 8.8
vertex 22 30 9.3
endloop
endfacet
facet normal -0.26 0.13 0.96
outer loop
vertex 18 24 9
vertex 22 30 9.3
vertex 18 30 8.2
endloop
endfacet
facet normal -0.24 0.08 0.97
outer loop
vertex 22 24 8.8
vertex 26 24 9.8
vertex 26 30 9.3
endloop
endfacet
facet normal 0 -0.08 1
outer loop
vertex 22 24 8.8
vertex 26 30 9.3
vertex 22 30 9.3
endloop
endfacet
facet normal 0.07 -0.03 1
outer loop
vertex 26 24 9.8
vertex 30 24 9.5
vertex 30 30 9.7
endloop
endfacet
facet normal -0.1 0.08 0.99
outer loop
vertex 26 24 9.8
vertex 30 30 9.7
vertex 26 30 9.3
endloop
endfacet
facet normal -0.55 -0.14 0.82
outer loop
vertex 30 24 9.5
vertex 34 24 12.2
vertex 34 30 13.2
endloop
endfacet
facet normal -0.66 -0.03 0.75
outer loop
vertex 30 24 9.5
vertex 34 30 13.2
vertex 30 30 9.7
endloop
endfacet
facet normal -0.67 -0.1 0.74
outer loop
vertex 34 24 12.2
vertex 38 24 15.8
vertex 38 30 16.6
endloop
endfacet
facet normal -0.64 -0.13 0.76
outer loop
vertex 34 24 12.2
vertex 38 30 16.6
vertex 34 30 13.2
endloop
endfacet
facet normal -0.98 -0.04 0.2
outer loop
vertex 38 24 15.8
vertex 42 24 35.3
vertex 42 30 36.6
endloop
endfacet
facet normal -0.98 -0.03 0.2
outer loop
vertex 38 24 15.8
vertex 42 30 36.6
vertex 38 30 16.6
endloop
endfacet
facet normal -0.85 0.13 0.5
outer loop
vertex 42 24 35.3
vertex 46 24 42.1
vertex 46 30 40.5
endloop
endfacet
facet normal -0.69 -0.15 0.71
outer loop
vertex 42 24 35.3
vertex 46 30 40.5
vertex 42 30 36.6
endloop
endfacet
facet normal 0.99 0.02 0.12
outer loop
vertex 46 24 42.1
vertex 50 24 9.7
vertex 50 30 8.8
endloop
endfacet
facet normal 0.99 0.03 0.13
outer loop
vertex 46 24 42.1
vertex 50 30 8.8
vertex 46 30 40.5
endloop
endfacet
facet normal 0.74 0.03 0.67
outer loop
vertex 50 24 9.7
vertex 54 24 5.3
vertex 54 30 5
endloop
endfacet
facet normal 0.68 0.11 0.72
outer loop
vertex 50 24 9.7
vertex 54 30 5
vertex 50 30 8.8
endloop
endfacet
facet normal 0.68 -0.1 0.73
outer loop
vertex -54 30 7.5
vertex -50 30 3.8
vertex -50 36 4.6
endloop
endfacet
facet normal 0.6 -0.01 0.8
outer loop
vertex -54 30 7.5
vertex -50 36 4.6
vertex -54 36 7.6
endloop
endfacet
facet normal -0.31 0.13 0.94
outer loop
vertex -50 30 3.8
vertex -46 30 5.1
vertex -46 36 4.3
endloop
endfacet
facet normal 0.07 -0.13 0.99
outer loop
vertex -50 30 3.8
vertex -46 36 4.3
vertex -50 36 4.6
endloop
endfacet
facet normal 0.24 -0.03 0.97
outer loop
vertex -46 30 5.1
vertex -42 30 4.1
vertex -42 36 4.3
endloop
endfacet
facet normal 0 0.13 0.99
outer loop
vertex -46 30 5.1
vertex -42 36 4.3
vertex -46 36 4.3
endloop
endfacet
facet normal -0.07 -0.18 0.98
outer loop
vertex -42 30 4.1
vertex -38 30 4.4
vertex -38 36 5.5
endloop
endfacet
facet normal -0.29 -0.03 0.96
outer loop
vertex -42 30 4.1
vertex -38 36 5.5
vertex -42 36 4.3
endloop
endfacet
facet normal 0 -0.12 0.99
outer loop
vertex -38 30 4.4
vertex -34 30 4.4
vertex -34 36 5.1
endloop
endfacet
facet normal 0.1 -0.18 0.98
outer loop
vertex -38 30 4.4
vertex -34 36 5.1
vertex -38 36 5.5
endloop
endfacet
facet normal -0.05 -0.23 0.97
outer loop
vertex -34 30 4.4
vertex -30 30 4.6
vertex -30 36 6
endloop
endfacet
facet normal -0.22 -0.11 0.97
outer loop
vertex -34 30 4.4
vertex -30 36 6
vertex -34 36 5.1
endloop
endfacet
facet normal -0.1 -0.16 0.98
outer loop
vertex -30 30 4.6
vertex -26 30 5
vertex -26 36 6
endloop
endfacet
facet normal 0 -0.23 0.97
outer loop
vertex -30 30 4.6
vertex -26 36 6
vertex -30 36 6
endloop
endfacet
facet normal -0.26 0.16 0.95
outer loop
vertex -26 30 5
vertex -22 30 6.1
vertex -22 36 5.1
endloop
endfacet
facet normal 0.22 -0.16 0.96
outer loop
vertex -26 30 5
vertex -22 36 5.1
vertex -26 36 6
endloop
endfacet
facet normal 0.43 -0.27 0.86
outer loop
vertex -22 30 6.1
vertex -18 30 4.1
vertex -18 36 6
endloop
endfacet
facet normal -0.22 0.16 0.96
outer loop
vertex -22 30 6.1
vertex -18 36 6
vertex -22 36 5.1
endloop
endfacet
facet normal -0.22 -0.16 0.96
outer loop
vertex -18 30 4.1
vertex -14 30 5
vertex -14 36 6
endloop
endfacet
facet normal 0 -0.3 0.95
outer loop
vertex -18 30 4.1
vertex -14 36 6
vertex -18 36 6
endloop
endfacet
facet normal -0.17 0.1 0.98
outer loop
vertex -14 30 5
vertex -10 30 5.7
vertex -10 36 5.1
endloop
endfacet
facet normal 0.22 -0.16 0.96
outer loop
vertex -14 30 5
vertex -10 36 5.1
vertex -14 36 6
endloop
endfacet
facet normal 0.26 -0.14 0.95
outer loop
vertex -10 30 5.7
vertex -6 30 4.6
vertex -6 36 5.5
endloop
endfacet
facet normal -0.1 0.1 0.99
outer loop
vertex -10 30 5.7
vertex -6 36 5.5
vertex -10 36 5.1
endloop
endfacet
facet normal -0.31 -0.05 0.95
outer loop
vertex -6 30 4.6
vertex -2 30 5.9
vertex -2 36 6.2
endloop
endfacet
facet normal -0.17 -0.15 0.97
outer loop
vertex -6 30 4.6
vertex -2 36 6.2
vertex -6 36 5.5
endloop
endfacet
facet normal 0.05 0 1
outer loop
vertex -2 30 5.9
vertex 2 30 5.7
vertex 2 36 5.7
endloop
endfacet
facet normal 0.12 -0.05 0.99
outer loop
vertex -2 30 5.9
vertex 2 36 5.7
vertex -2 36 6.2
endloop
endfacet
facet normal -0.24 0.13 0.96
outer loop
vertex 2 30 5.7
vertex 6 30 6.7
vertex 6 36 5.9
endloop
endfacet
facet normal -0.05 0 1
outer loop
vertex 2 30 5.7
vertex 6 36 5.9
vertex 2 36 5.7
endloop
endfacet
facet normal 0.07 -0.26 0.96
outer loop
vertex 6 30 6.7
vertex 10 30 6.4
vertex 10 36 8
endloop
endfacet
facet normal -0.46 0.12 0.88
outer loop
vertex 6 30 6.7
vertex 10 36 8
vertex 6 36 5.9
endloop
endfacet
facet normal -0.3 -0.19 0.93
outer loop
vertex 10 30 6.4
vertex 14 30 7.7
vertex 14 36 8.9
endloop
endfacet
facet normal -0.21 -0.25 0.94
outer loop
vertex 10 30 6.4
vertex 14 36 8.9
vertex 10 36 8
endloop
endfacet
facet normal -0.12 -0.11 0.99
outer loop
vertex 14 30 7.7
vertex 18 30 8.2
vertex 18 36 8.9
endloop
endfacet
facet normal 0 -0.2 0.98
outer loop
vertex 14 30 7.7
vertex 18 36 8.9
vertex 14 36 8.9
endloop
endfacet
facet normal -0.27 -0.02 0.96
outer loop
vertex 18 30 8.2
vertex 22 30 9.3
vertex 22 36 9.4
endloop
endfacet
facet normal -0.12 -0.11 0.99
outer loop
vertex 18 30 8.2
vertex 22 36 9.4
vertex 18 36 8.9
endloop
endfacet
facet normal 0 -0.26 0.97
outer loop
vertex 22 30 9.3
vertex 26 30 9.3
vertex 26 36 10.9
endloop
endfacet
facet normal -0.35 -0.02 0.94
outer loop
vertex 22 30 9.3
vertex 26 36 10.9
vertex 22 36 9.4
endloop
endfacet
facet normal -0.09 -0.42 0.9
outer loop
vertex 26 30 9.3
vertex 30 30 9.7
vertex 30 36 12.5
endloop
endfacet
facet normal -0.36 -0.24 0.9
outer loop
vertex 26 30 9.3
vertex 30 36 12.5
vertex 26 36 10.9
endloop
endfacet
facet normal -0.64 -0.25 0.73
outer loop
vertex 30 30 9.7
vertex 34 30 13.2
vertex 34 36 15.3
endloop
endfacet
facet normal -0.54 -0.36 0.77
outer loop
vertex 30 30 9.7
vertex 34 36 15.3
vertex 30 36 12.5
endloop
endfacet
facet normal -0.51 -0.62 0.59
outer loop
vertex 34 30 13.2
vertex 38 30 16.6
vertex 38 36 22.9
endloop
endfacet
facet normal -0.87 -0.16 0.46
outer loop
vertex 34 30 13.2
vertex 38 36 22.9
vertex 34 36 15.3
endloop
endfacet
facet normal -0.98 -0.08 0.2
outer loop
vertex 38 30 16.6
vertex 42 30 36.6
vertex 42 36 39.2
endloop
endfacet
facet normal -0.94 -0.24 0.23
outer loop
vertex 38 30 16.6
vertex 42 36 39.2
vertex 38 36 22.9
endloop
endfacet
facet normal -0.49 0.71 0.51
outer loop
vertex 42 30 36.6
vertex 46 30 40.5
vertex 46 36 32.1
endloop
endfacet
facet normal 0.85 -0.21 0.48
outer loop
vertex 42 30 36.6
vertex 46 36 32.1
vertex 42 36 39.2
endloop
endfacet
facet normal 0.99 0.02 0.13
outer loop
vertex 46 30 40.5
vertex 50 30 8.8
vertex 50 36 7.9
endloop
endfacet
facet normal 0.96 0.22 0.16
outer loop
vertex 46 30 40.5
vertex 50 36 7.9
vertex 46 36 32.1
endloop
endfacet
facet normal 0.69 -0.01 0.72
outer loop
vertex 50 30 8.8
vertex 54 30 5
vertex 54 36 5.1
endloop
endfacet
facet normal 0.57 0.12 0.81
outer loop
vertex 50 30 8.8
vertex 54 36 5.1
vertex 50 36 7.9
endloop
endfacet
facet normal 0.59 0.21 0.78
outer loop
vertex -54 36 7.6
vertex -50 36 4.6
vertex -50 42 3
endloop
endfacet
facet normal 0.83 -0.13 0.55
outer loop
vertex -54 36 7.6
vertex -50 42 3
vertex -54 42 9
endloop
endfacet
facet normal 0.07 -0.03 1
outer loop
vertex -50 36 4.6
vertex -46 36 4.3
vertex -46 42 4.5
endloop
endfacet
facet normal -0.34 0.24 0.91
outer loop
vertex -50 36 4.6
vertex -46 42 4.5
vertex -50 42 3
endloop
endfacet
facet normal 0 -0.1 1
outer loop
vertex -46 36 4.3
vertex -42 36 4.3
vertex -42 42 4.9
endloop
endfacet
facet normal -0.1 -0.03 0.99
outer loop
vertex -46 36 4.3
vertex -42 42 4.9
vertex -46 42 4.5
endloop
endfacet
facet normal -0.29 0.1 0.95
outer loop
vertex -42 36 4.3
vertex -38 36 5.5
vertex -38 42 4.9
endloop
endfacet
facet normal 0 -0.1 1
outer loop
vertex -42 36 4.3
vertex -38 42 4.9
vertex -42 42 4.9
endloop
endfacet
facet normal 0.09 0.33 0.94
outer loop
vertex -38 36 5.5
vertex -34 36 5.1
vertex -34 42 3
endloop
endfacet
facet normal 0.43 0.09 0.9
outer loop
vertex -38 36 5.5
vertex -34 42 3
vertex -38 42 4.9
endloop
endfacet
facet normal -0.22 0.18 0.96
outer loop
vertex -34 36 5.1
vertex -30 36 6
vertex -30 42 4.9
endloop
endfacet
facet normal -0.41 0.3 0.86
outer loop
vertex -34 36 5.1
vertex -30 42 4.9
vertex -34 42 3
endloop
endfacet
facet normal 0 -0.02 1
outer loop
vertex -30 36 6
vertex -26 36 6
vertex -26 42 6.1
endloop
endfacet
facet normal -0.28 0.17 0.94
outer loop
vertex -30 36 6
vertex -26 42 6.1
vertex -30 42 4.9
endloop
endfacet
facet normal 0.22 0.03 0.98
outer loop
vertex -26 36 6
vertex -22 36 5.1
vertex -22 42 4.9
endloop
endfacet
facet normal 0.29 -0.02 0.96
outer loop
vertex -26 36 6
vertex -22 42 4.9
vertex -26 42 6.1
endloop
endfacet
facet normal -0.21 0.24 0.95
outer loop
vertex -22 36 5.1
vertex -18 36 6
vertex -18 42 4.5
endloop
endfacet
facet normal 0.1 0.03 0.99
outer loop
vertex -22 36 5.1
vertex -18 42 4.5
vertex -22 42 4.9
endloop
endfacet
facet normal -0 0.02 1
outer loop
vertex -18 36 6
vertex -14 36 6
vertex -14 42 5.9
endloop
endfacet
facet normal -0.32 0.23 0.92
outer loop
vertex -18 36 6
vertex -14 42 5.9
vertex -18 42 4.5
endloop
endfacet
facet normal 0.22 -0.13 0.97
outer loop
vertex -14 36 6
vertex -10 36 5.1
vertex -10 42 5.9
endloop
endfacet
facet normal 0 0.02 1
outer loop
vertex -14 36 6
vertex -10 42 5.9
vertex -14 42 5.9
endloop
endfacet
facet normal -0.1 0.1 0.99
outer loop
vertex -10 36 5.1
vertex -6 36 5.5
vertex -6 42 4.9
endloop
endfacet
facet normal 0.24 -0.13 0.96
outer loop
vertex -10 36 5.1
vertex -6 42 4.9
vertex -10 42 5.9
endloop
endfacet
facet normal -0.17 0.16 0.97
outer loop
vertex -6 36 5.5
vertex -2 36 6.2
vertex -2 42 5.2
endloop
endfacet
facet normal -0.07 0.1 0.99
outer loop
vertex -6 36 5.5
vertex -2 42 5.2
vertex -6 42 4.9
endloop
endfacet
facet normal 0.12 -0.27 0.96
outer loop
vertex -2 36 6.2
vertex 2 36 5.7
vertex 2 42 7.4
endloop
endfacet
facet normal -0.48 0.14 0.87
outer loop
vertex -2 36 6.2
vertex 2 42 7.4
vertex -2 42 5.2
endloop
endfacet
facet normal -0.05 0.16 0.99
outer loop
vertex 2 36 5.7
vertex 6 36 5.9
vertex 6 42 4.9
endloop
endfacet
facet normal 0.52 -0.23 0.82
outer loop
vertex 2 36 5.7
vertex 6 42 4.9
vertex 2 42 7.4
endloop
endfacet
facet normal -0.46 0.07 0.88
outer loop
vertex 6 36 5.9
vertex 10 36 8
vertex 10 42 7.5
endloop
endfacet
facet normal -0.54 0.14 0.83
outer loop
vertex 6 36 5.9
vertex 10 42 7.5
vertex 6 42 4.9
endloop
endfacet
facet normal -0.22 0.11 0.97
outer loop
vertex 10 36 8
vertex 14 36 8.9
vertex 14 42 8.2
endloop
endfacet
facet normal -0.17 0.08 0.98
outer loop
vertex 10 36 8
vertex 14 42 8.2
vertex 10 42 7.5
endloop
endfacet
facet normal -0 0.07 1
outer loop
vertex 14 36 8.9
vertex 18 36 8.9
vertex 18 42 8.5
endloop
endfacet
facet normal -0.07 0.12 0.99
outer loop
vertex 14 36 8.9
vertex 18 42 8.5
vertex 14 42 8.2
endloop
endfacet
facet normal -0.12 -0.03 0.99
outer loop
vertex 18 36 8.9
vertex 22 36 9.4
vertex 22 42 9.6
endloop
endfacet
facet normal -0.26 0.06 0.96
outer loop
vertex 18 36 8.9
vertex 22 42 9.6
vertex 18 42 8.5
endloop
endfacet
facet normal -0.35 -0.02 0.94
outer loop
vertex 22 36 9.4
vertex 26 36 10.9
vertex 26 42 11
endloop
endfacet
facet normal -0.33 -0.03 0.94
outer loop
vertex 22 36 9.4
vertex 26 42 11
vertex 22 42 9.6
endloop
endfacet
facet normal -0.37 -0.05 0.93
outer loop
vertex 26 36 10.9
vertex 30 36 12.5
vertex 30 42 12.8
endloop
endfacet
facet normal -0.41 -0.02 0.91
outer loop
vertex 26 36 10.9
vertex 30 42 12.8
vertex 26 42 11
endloop
endfacet
facet normal -0.57 -0.1 0.82
outer loop
vertex 30 36 12.5
vertex 34 36 15.3
vertex 34 42 16
endloop
endfacet
facet normal -0.62 -0.04 0.78
outer loop
vertex 30 36 12.5
vertex 34 42 16
vertex 30 42 12.8
endloop
endfacet
facet normal -0.88 0.09 0.46
outer loop
vertex 34 36 15.3
vertex 38 36 22.9
vertex 38 42 21.8
endloop
endfacet
facet normal -0.82 -0.07 0.57
outer loop
vertex 34 36 15.3
vertex 38 42 21.8
vertex 34 42 16
endloop
endfacet
facet normal -0.97 0.02 0.24
outer loop
vertex 38 36 22.9
vertex 42 36 39.2
vertex 42 42 38.7
endloop
endfacet
facet normal -0.97 0.04 0.23
outer loop
vertex 38 36 22.9
vertex 42 42 38.7
vertex 38 42 21.8
endloop
endfacet
facet normal 0.87 -0.08 0.49
outer loop
vertex 42 36 39.2
vertex 46 36 32.1
vertex 46 42 33.1
endloop
endfacet
facet normal 0.81 0.05 0.58
outer loop
vertex 42 36 39.2
vertex 46 42 33.1
vertex 42 42 38.7
endloop
endfacet
facet normal 0.99 -0.03 0.16
outer loop
vertex 46 36 32.1
vertex 50 36 7.9
vertex 50 42 8.9
endloop
endfacet
facet normal 0.99 -0.03 0.16
outer loop
vertex 46 36 32.1
vertex 50 42 8.9
vertex 46 42 33.1
endloop
endfacet
facet normal 0.57 0.08 0.82
outer loop
vertex 50 36 7.9
vertex 54 36 5.1
vertex 54 42 4.5
endloop
endfacet
facet normal 0.74 -0.11 0.67
outer loop
vertex 50 36 7.9
vertex 54 42 4.5
vertex 50 42 8.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -42 0
vertex -50 -42 0
vertex -50 -42 4.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -42 0
vertex -50 -42 4.3
vertex -54 -42 7.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -50 42 0
vertex -54 42 0
vertex -54 42 9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -50 42 0
vertex -54 42 9
vertex -50 42 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -50 -42 0
vertex -46 -42 0
vertex -46 -42 3.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -50 -42 0
vertex -46 -42 3.9
vertex -50 -42 4.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -46 42 0
vertex -50 42 0
vertex -50 42 3
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -46 42 0
vertex -50 42 3
vertex -46 42 4.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -42 0
vertex -42 -42 0
vertex -42 -42 4.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -42 0
vertex -42 -42 4.3
vertex -46 -42 3.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -42 42 0
vertex -46 42 0
vertex -46 42 4.5
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -42 42 0
vertex -46 42 4.5
vertex -42 42 4.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -42 -42 0
vertex -38 -42 0
vertex -38 -42 4.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -42 -42 0
vertex -38 -42 4.5
vertex -42 -42 4.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -38 42 0
vertex -42 42 0
vertex -42 42 4.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -38 42 0
vertex -42 42 4.9
vertex -38 42 4.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -38 -42 0
vertex -34 -42 0
vertex -34 -42 4.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -38 -42 0
vertex -34 -42 4.3
vertex -38 -42 4.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -34 42 0
vertex -38 42 0
vertex -38 42 4.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -34 42 0
vertex -38 42 4.9
vertex -34 42 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34 -42 0
vertex -30 -42 0
vertex -30 -42 5.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34 -42 0
vertex -30 -42 5.2
vertex -34 -42 4.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30 42 0
vertex -34 42 0
vertex -34 42 3
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -30 42 0
vertex -34 42 3
vertex -30 42 4.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30 -42 0
vertex -26 -42 0
vertex -26 -42 4.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30 -42 0
vertex -26 -42 4.5
vertex -30 -42 5.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -26 42 0
vertex -30 42 0
vertex -30 42 4.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -26 42 0
vertex -30 42 4.9
vertex -26 42 6.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26 -42 0
vertex -22 -42 0
vertex -22 -42 5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26 -42 0
vertex -22 -42 5
vertex -26 -42 4.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -22 42 0
vertex -26 42 0
vertex -26 42 6.1
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -22 42 0
vertex -26 42 6.1
vertex -22 42 4.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -22 -42 0
vertex -18 -42 0
vertex -18 -42 5.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -22 -42 0
vertex -18 -42 5.7
vertex -22 -42 5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -18 42 0
vertex -22 42 0
vertex -22 42 4.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -18 42 0
vertex -22 42 4.9
vertex -18 42 4.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -18 -42 0
vertex -14 -42 0
vertex -14 -42 6.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -18 -42 0
vertex -14 -42 6.3
vertex -18 -42 5.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -14 42 0
vertex -18 42 0
vertex -18 42 4.5
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -14 42 0
vertex -18 42 4.5
vertex -14 42 5.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -14 -42 0
vertex -10 -42 0
vertex -10 -42 5.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -14 -42 0
vertex -10 -42 5.5
vertex -14 -42 6.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10 42 0
vertex -14 42 0
vertex -14 42 5.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -10 42 0
vertex -14 42 5.9
vertex -10 42 5.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -10 -42 0
vertex -6 -42 0
vertex -6 -42 6.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -10 -42 0
vertex -6 -42 6.2
vertex -10 -42 5.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -6 42 0
vertex -10 42 0
vertex -10 42 5.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -6 42 0
vertex -10 42 5.9
vertex -6 42 4.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -6 -42 0
vertex -2 -42 0
vertex -2 -42 6.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -6 -42 0
vertex -2 -42 6.3
vertex -6 -42 6.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -2 42 0
vertex -6 42 0
vertex -6 42 4.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -2 42 0
vertex -6 42 4.9
vertex -2 42 5.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -2 -42 0
vertex 2 -42 0
vertex 2 -42 6.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -2 -42 0
vertex 2 -42 6.2
vertex -2 -42 6.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 2 42 0
vertex -2 42 0
vertex -2 42 5.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 2 42 0
vertex -2 42 5.2
vertex 2 42 7.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 2 -42 0
vertex 6 -42 0
vertex 6 -42 7.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 2 -42 0
vertex 6 -42 7.5
vertex 2 -42 6.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 6 42 0
vertex 2 42 0
vertex 2 42 7.4
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 6 42 0
vertex 2 42 7.4
vertex 6 42 4.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6 -42 0
vertex 10 -42 0
vertex 10 -42 8.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6 -42 0
vertex 10 -42 8.6
vertex 6 -42 7.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 10 42 0
vertex 6 42 0
vertex 6 42 4.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 10 42 0
vertex 6 42 4.9
vertex 10 42 7.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 10 -42 0
vertex 14 -42 0
vertex 14 -42 9.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 10 -42 0
vertex 14 -42 9.1
vertex 10 -42 8.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 14 42 0
vertex 10 42 0
vertex 10 42 7.5
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 14 42 0
vertex 10 42 7.5
vertex 14 42 8.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14 -42 0
vertex 18 -42 0
vertex 18 -42 9.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14 -42 0
vertex 18 -42 9.7
vertex 14 -42 9.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 18 42 0
vertex 14 42 0
vertex 14 42 8.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 18 42 0
vertex 14 42 8.2
vertex 18 42 8.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 18 -42 0
vertex 22 -42 0
vertex 22 -42 11.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 18 -42 0
vertex 22 -42 11.7
vertex 18 -42 9.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 22 42 0
vertex 18 42 0
vertex 18 42 8.5
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 22 42 0
vertex 18 42 8.5
vertex 22 42 9.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 22 -42 0
vertex 26 -42 0
vertex 26 -42 13.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 22 -42 0
vertex 26 -42 13.4
vertex 22 -42 11.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 26 42 0
vertex 22 42 0
vertex 22 42 9.6
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 26 42 0
vertex 22 42 9.6
vertex 26 42 11
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26 -42 0
vertex 30 -42 0
vertex 30 -42 15.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26 -42 0
vertex 30 -42 15.6
vertex 26 -42 13.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 30 42 0
vertex 26 42 0
vertex 26 42 11
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 30 42 0
vertex 26 42 11
vertex 30 42 12.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 30 -42 0
vertex 34 -42 0
vertex 34 -42 22.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 30 -42 0
vertex 34 -42 22.5
vertex 30 -42 15.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34 42 0
vertex 30 42 0
vertex 30 42 12.8
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 34 42 0
vertex 30 42 12.8
vertex 34 42 16
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 34 -42 0
vertex 38 -42 0
vertex 38 -42 30.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 34 -42 0
vertex 38 -42 30.8
vertex 34 -42 22.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 38 42 0
vertex 34 42 0
vertex 34 42 16
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 38 42 0
vertex 34 42 16
vertex 38 42 21.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 38 -42 0
vertex 42 -42 0
vertex 42 -42 33.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 38 -42 0
vertex 42 -42 33.8
vertex 38 -42 30.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 42 42 0
vertex 38 42 0
vertex 38 42 21.8
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 42 42 0
vertex 38 42 21.8
vertex 42 42 38.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 42 -42 0
vertex 46 -42 0
vertex 46 -42 24.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 42 -42 0
vertex 46 -42 24.2
vertex 42 -42 33.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 46 42 0
vertex 42 42 0
vertex 42 42 38.7
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 46 42 0
vertex 42 42 38.7
vertex 46 42 33.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 46 -42 0
vertex 50 -42 0
vertex 50 -42 5.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 46 -42 0
vertex 50 -42 5.9
vertex 46 -42 24.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 50 42 0
vertex 46 42 0
vertex 46 42 33.1
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 50 42 0
vertex 46 42 33.1
vertex 50 42 8.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 50 -42 0
vertex 54 -42 0
vertex 54 -42 5.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 50 -42 0
vertex 54 -42 5.2
vertex 50 -42 5.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 54 42 0
vertex 50 42 0
vertex 50 42 8.9
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 54 42 0
vertex 50 42 8.9
vertex 54 42 4.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -36 0
vertex -54 -42 0
vertex -54 -42 7.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -36 0
vertex -54 -42 7.2
vertex -54 -36 7.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -42 0
vertex 54 -36 0
vertex 54 -36 4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -42 0
vertex 54 -36 4
vertex 54 -42 5.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -30 0
vertex -54 -36 0
vertex -54 -36 7.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -30 0
vertex -54 -36 7.2
vertex -54 -30 6.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -36 0
vertex 54 -30 0
vertex 54 -30 4.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -36 0
vertex 54 -30 4.4
vertex 54 -36 4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -24 0
vertex -54 -30 0
vertex -54 -30 6.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -24 0
vertex -54 -30 6.5
vertex -54 -24 5.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -30 0
vertex 54 -24 0
vertex 54 -24 5.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -30 0
vertex 54 -24 5.6
vertex 54 -30 4.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -18 0
vertex -54 -24 0
vertex -54 -24 5.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -18 0
vertex -54 -24 5.9
vertex -54 -18 6.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -24 0
vertex 54 -18 0
vertex 54 -18 3.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -24 0
vertex 54 -18 3.8
vertex 54 -24 5.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -12 0
vertex -54 -18 0
vertex -54 -18 6.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -12 0
vertex -54 -18 6.4
vertex -54 -12 6.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -18 0
vertex 54 -12 0
vertex 54 -12 5.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -18 0
vertex 54 -12 5.6
vertex 54 -18 3.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -6 0
vertex -54 -12 0
vertex -54 -12 6.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 -6 0
vertex -54 -12 6.7
vertex -54 -6 6.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -12 0
vertex 54 -6 0
vertex 54 -6 6.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -12 0
vertex 54 -6 6.3
vertex 54 -12 5.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 0 0
vertex -54 -6 0
vertex -54 -6 6.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 0 0
vertex -54 -6 6.9
vertex -54 0 6.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -6 0
vertex 54 0 0
vertex 54 0 6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 -6 0
vertex 54 0 6
vertex 54 -6 6.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 6 0
vertex -54 0 0
vertex -54 0 6.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 6 0
vertex -54 0 6.6
vertex -54 6 6.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 0 0
vertex 54 6 0
vertex 54 6 5.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 0 0
vertex 54 6 5.1
vertex 54 0 6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 12 0
vertex -54 6 0
vertex -54 6 6.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 12 0
vertex -54 6 6.7
vertex -54 12 6.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 6 0
vertex 54 12 0
vertex 54 12 4.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 6 0
vertex 54 12 4.6
vertex 54 6 5.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 18 0
vertex -54 12 0
vertex -54 12 6.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 18 0
vertex -54 12 6.9
vertex -54 18 6.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 12 0
vertex 54 18 0
vertex 54 18 4.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 12 0
vertex 54 18 4.9
vertex 54 12 4.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 24 0
vertex -54 18 0
vertex -54 18 6.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 24 0
vertex -54 18 6.9
vertex -54 24 7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 18 0
vertex 54 24 0
vertex 54 24 5.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 18 0
vertex 54 24 5.3
vertex 54 18 4.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 30 0
vertex -54 24 0
vertex -54 24 7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 30 0
vertex -54 24 7
vertex -54 30 7.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 24 0
vertex 54 30 0
vertex 54 30 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 24 0
vertex 54 30 5
vertex 54 24 5.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 36 0
vertex -54 30 0
vertex -54 30 7.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 36 0
vertex -54 30 7.5
vertex -54 36 7.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 30 0
vertex 54 36 0
vertex 54 36 5.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 30 0
vertex 54 36 5.1
vertex 54 30 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 42 0
vertex -54 36 0
vertex -54 36 7.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -54 42 0
vertex -54 36 7.6
vertex -54 42 9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 36 0
vertex 54 42 0
vertex 54 42 4.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 54 36 0
vertex 54 42 4.5
vertex 54 36 5.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -54 42 0
vertex 54 42 0
vertex 54 -42 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -54 42 0
vertex 54 -42 0
vertex -54 -42 0
endloop
endfacet
endsolid marks
```

</details>

### This year

<img src="assets/s2/year.svg" width="100%" alt="Contributions over the last twelve months, one tower per day">

<picture><source media="(max-width: 600px)" srcset="assets/s2/commits-m.svg"><img src="assets/s2/commits.svg" width="100%" alt="Latest commits"></picture>

### Smaller builds

<p align="center">
<a href="https://github.com/IshanGite/EyesUp"><picture><source media="(max-width: 600px)" srcset="assets/s2/more/eyesup-m.svg"><img src="assets/s2/more/eyesup.svg" alt="EyesUp. Voice copilot for gig riders."></picture></a>
<a href="https://github.com/IshanGite/Tungsten-CC"><picture><source media="(max-width: 600px)" srcset="assets/s2/more/tungsten-m.svg"><img src="assets/s2/more/tungsten.svg" alt="Tungsten-CC. A C compiler, in progress."></picture></a>
<a href="https://github.com/IshanGite/Axiom-FSM"><picture><source media="(max-width: 600px)" srcset="assets/s2/more/axiom-m.svg"><img src="assets/s2/more/axiom.svg" alt="Axiom-FSM. Parsers from state machines."></picture></a>
<a href="https://github.com/IshanGite/Spatio-Temporal-Tumour-Detection"><picture><source media="(max-width: 600px)" srcset="assets/s2/more/tumour-m.svg"><img src="assets/s2/more/tumour.svg" alt="Tumour U-Net. Predicts a tumour's next shape."></picture></a>
<a href="https://github.com/IshanGite/DepthCore"><picture><source media="(max-width: 600px)" srcset="assets/s2/more/depthcore-m.svg"><img src="assets/s2/more/depthcore.svg" alt="DepthCore. Early 3D geometry in C++."></picture></a>
<a href="https://github.com/IshanGite/til"><picture><source media="(max-width: 600px)" srcset="assets/s2/more/til-m.svg"><img src="assets/s2/more/til.svg" alt="Field Notes. Systems, quant and AI notes."></picture></a>
</p>

### Tools

<img src="assets/s2/tools.svg" width="100%" alt="Python, Rust, C++20, Kotlin, TypeScript, C, TLA+, Polars, NumPy, PyTorch, Z3, Ragel, FastAPI, Ollama, SQLCipher, SEC EDGAR">

<br>

<a href="mailto:gite.ishan@gmail.com"><img src="assets/s2/satin/close.webp" width="100%" alt="gite.ishan@gmail.com"></a>

<sub>The artwork is drawn by code in this repository: <a href="scripts/art.py">art.py</a> for the diagrams, <a href="scripts/render">a shader</a> for the satin. EyesUp and Tumour U-Net were team projects.</sub>
