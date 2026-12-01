# CHECKLIST — tiny-checkers-01-run-20261201 ($250)

Size: main.py <=4096 B (4050); repo <=8192 B; no file >4096 B; main.py alone is the engine (stdlib only, reads no other file); MIT LICENSE; files: main.py, README.md, LICENSE, CHECKLIST.md, REVISION.md.

Rules (OpenSpiel): Black first; man fwd 1 diag step/capture; king all 4 diags, 1 sq; capture compulsory, free choice; multi-jump same piece; crowning ends the move; no legal move = loss; 40 plies no capture / 400 plies = draw; no repetition/agreement draw; own 3-move ballot per game; odds remove my men (a1 / a1+g1 Black; h8 / h8+b8 White).

Trial: read MAKEFUN_PROMPT_FILE; env at MAKEFUN_ENV_URL; seed MAKEFUN_TRIAL_SEED; POST /game {}, POST /move {game, move}; exit on "done"; position: 32 letters + side + quiet plies; <=24 games, colours alternate, unplayed = loss; clock 360 s/trial, 10 s/move.

Strength: fixed node budget/move (7500), never wall clock, no unseeded randomness; every move <<10 s; NO model calls; beat house baseline (checkers-lite 4KB port, depth 7); aim top 46. Ladder 0–2022; house PST varies +/-4/game.

README/About: README has 3 LIVE badges (brand+rank+reward), slug tiny-checkers-01-run-20261201, Janetide/tiny-checkers, no placeholders. GitHub About (main agent): website https://make.fun/c/tiny-checkers-01-run-20261201, topic "makefun".

Limits: max 1 submit/day, 5 total. grade-local trial-0 (see REVISION.md). No commit/push/submit by builder.
