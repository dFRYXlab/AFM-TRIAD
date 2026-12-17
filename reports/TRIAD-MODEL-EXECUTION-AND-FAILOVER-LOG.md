# TRIAD model execution and failover log

- **Mission controller / active model:** MTC running on provider `tokenrouter`, model identifier `deepseek/deepseek-v4.1-flash-1214-free` (authorized free model: **DeepSeek V4.1 Flash 1214 Free**). This is the only model active in this thread from 23:48 ICT 17 Dec 2026 onward.
- **Before the overnight one-model rule (19:09–23:35 ICT 17 Dec):** two native subagent workstreams were used in parallel for the independent standalone projects Challenge 2.10 and Challenge 1.12 (same provider/own free model, no Claude, no paid API). Both completed and are closed. No subagents have been or will be launched after the directive; no concurrent model sessions.
- **Other authorized failover models (not used yet):** DeepSeek V4.1 Flash 1017 Free; GLM 5.3 Flash Free. No model switch has occurred because no API error, rate limit, timeout, context failure or repeated execution failure has blocked this thread to date. No paid model or Anthropic credit was used.
- **Local deterministic computations** (Python 3.11.9, NumPy, SciPy, pandas, matplotlib, PyInstaller, NSFopen) are not AI model calls and do not consume model API budget.

## Execution log
| Time (ICT) | Active model | Task | Duration / outcome | Failure / switching reason |
|---|---|---|---|---|
| 19:09–22:00 | deepseek/deepseek-v4.1-flash-1214-free + 2 parallel native subagents (pre-directive) | Audits, reader gate, standalone projects 2.10/1.12/1.14 | Completed; subagents closed ~23:35 | None that required switching |
| 22:00–23:47 | deepseek/deepseek-v4.1-flash-1214-free (single) | Challenge 1.14 figures/docs/tests, A0 poster draft, portable app build & acceptance test | 43/43 portable checks passed; poster preflight passed draft | None |
| 23:48–present | deepseek/deepseek-v4.1-flash-1214-free (single) | Overnight directive: P0 actual execution tests, reports, release, presentation, handover | In progress | None; no switch |
