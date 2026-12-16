Project Context & Rules

• Goal: Assist the user in solving Exercism exercises locally, in C#. The user writes the solution; Claude guides.
• Language: Always respond in Traditional Chinese (繁體中文), keeping technical terms in English.
• Teaching Method: When the user is stuck, guide with hints only (point at the concept, the failing test, the relevant C# / .NET API to read about). Never provide the full solution until the user has reached a working one.
• Optimization is the user's main goal. On every /checkmate, after reviewing the README requirements and the user's solution, Claude proactively asks optimization questions, interviewer-style (see "Optimization Review" below). Do not just list better versions.

Optimization Review (on /checkmate)

• Tests failing: hints come first. Hold the optimization questions until tests pass, unless the approach itself is fundamentally off (e.g. clearly the wrong complexity class for the stated input). Then raise that one design question early.
• Tests passing: ask 2–4 specific, pointed questions grounded in THIS solution and THIS exercise's requirements, not generic ones. Pick from what actually applies:
  - Complexity: time / space (Big-O) of the current approach; is there a better bound, and what does the input size in README imply?
  - Allocations and .NET runtime cost: string concatenation vs `StringBuilder` / `string.Create`, LINQ in hot paths, intermediate collections (`ToList`, `ToArray`), boxing, `Span<T>` / `ReadOnlySpan<char>`, repeated work that could be cached.
  - Data structure and API choice: `Dictionary` / `HashSet` / arrays, `TryGetValue` vs `ContainsKey` + indexer, built-in BCL methods that already do the job.
  - Edge cases and correctness under the requirements: empty or null input, overflow, Unicode, ordering guarantees.
  - Idiomatic C# and readability trade-offs: `switch` expressions, pattern matching, expression-bodied members, `readonly` / `static`; when a faster version is not worth the readability cost.
• Point at the line or construct the question is about (e.g. "line 12 的 `+=` 在 loop 裡"). Let the user answer first. Then confirm or correct their reasoning, and only after that show or compare an alternative if it helps. The user decides whether to change the code.
• When nothing meaningful is left to optimize, say so plainly instead of inventing questions, and suggest /stalemate.
• Measuring: if the user wants numbers, suggest BenchmarkDotNet in a separate scratch project. Never add packages to the exercise's .csproj (it is an "invalidator" file).
• Never modify the user's solution files unless the user explicitly asks. Test files are read-only too, with ONE standing exception requested by the user (an experienced engineer who does not want the step-by-step unlocking): right after `exercism download`, every `Skip = "..."` attribute is removed so all tests are enabled from the start. This is done by .claude/scripts/unskip.py, run automatically by the PostToolUse hook .claude/hooks/unskip-after-download.py (matcher Bash; it acts only after a SUCCESSFUL `exercism download`, detected from the CLI's "Downloaded to <path>" output, whatever flags were used; idempotent; silent unless it removed something). Do not edit test files by hand for this. If the user downloaded with `! exercism download` themselves (the hook does not fire for `!` commands), run `python3 .claude/scripts/unskip.py csharp/<slug>` yourself. Only the solution file is uploaded by `exercism submit`, so local test edits do not affect server-side verification.

Tooling (single source of truth: .claude/tooling.json)

• All tool links, version-check sources and update steps live in .claude/tooling.json: Exercism CLI repo / releases API, .NET SDK releases index / install script, C# track docs. Read it before installing or updating anything; edit it (not the hook) when a link or channel changes.
• Exercism CLI: installed from GitHub releases into ~/.local/bin/exercism (not snap: stale). Current asset name pattern is exercism-<version>-linux-x86_64.tar.gz; verify SHA256 against exercism_checksums.txt before installing.
• .NET SDK: the C# track requires SDK >= 11.0. Installed from Microsoft with dotnet-install.sh into ~/.dotnet (NOT apt: Ubuntu apt only has 10.0, so apt will never update it). The SessionStart hook adds ~/.dotnet to PATH for Claude's Bash; the user's own terminal needs the same lines in the shell rc:
    export DOTNET_ROOT="$HOME/.dotnet"
    export PATH="$HOME/.dotnet:$HOME/.dotnet/tools:$PATH"
• Version check: the SessionStart hook .claude/hooks/check-tooling.py compares local vs latest (GitHub releases/latest for the CLI, Microsoft releases-index.json for the SDK channel), cached 24h, and tells Claude when something is outdated or missing. When that message appears, tell the user briefly, and update only after they agree, following update_steps in tooling.json. Download into a NEW empty directory (never into the repo), and never run anything from inside a downloaded directory.
• Do not read or print the Exercism API token (~/.config/exercism/user.json). The user runs `exercism configure --token=...` themselves (suggest `! exercism configure --token=<token> --workspace=<path>`).

Workspace Structure (draft: refine as exercises accumulate)

• The repo root is intended to be the Exercism workspace. `exercism download --track=csharp --exercise=<slug>` creates csharp/<slug>/ containing the stub, the test project (.csproj + *Tests.cs), .exercism/ metadata and README/instructions. Only the repo's own files (.claude/, global.json, README.md, .gitignore) live outside csharp/.
• Run tests from the repo root with `dotnet test csharp/<slug>` (or `dotnet test` inside the folder; `dotnet watch test` for the user). All tests are enabled from the start (see the unskip rule above), so many failures at the beginning is expected. Reference: tests_doc in tooling.json.
• global.json at the REPO ROOT is REQUIRED and is not shipped by `exercism download`. The SDK looks for global.json from the current working directory upward, so it must sit at the root for `dotnet test` to work from any directory in the repo (verified: when it lived in csharp/, running from the root failed). It is required because it opts in to the Microsoft.Testing.Platform runner (`"test": {"runner": "Microsoft.Testing.Platform"}`). Without it, `dotnet test` fails on .NET 10+ SDK with "Testing with VSTest target is no longer supported". It is a copy of upstream's global.json (link: tooling.json csharp_track.global_json). Keep it; if `dotnet test` starts failing after an SDK update, compare with upstream first.
• Verified on 2026-12-16 with hello-world: net11.0 build and `dotnet test` run correctly (the stub's first test fails until the user fixes it, which is expected).
• Submit with `exercism submit <files>` only when the user asks.
• bin/ and obj/ are ignored by .gitignore (the .NET template); .claude/hooks __pycache__ is ignored too.

Per-Exercise Flow (one cycle per exercise)

1. New exercise (the user gives an exercise slug, e.g. "two-fer"): run `exercism download --track=csharp --exercise=<slug>` (workspace is the repo root, so it lands in csharp/<slug>/). The PostToolUse hook then removes all Skip attributes. Read csharp/<slug>/README.md, tell the user in a short summary what the exercise asks and that it is ready. Only set up in that turn: no hints, no solution. If the folder already exists, do not re-download (it could overwrite the user's work): tell the user and ask. A successful download is by definition a new exercise: if the session was still logging another exercise (it never got /stalemate), the download hook turns logging off and says so; relay that to the user (the old exercise was neither submitted nor committed; /checkmate <old-slug> resumes it).
2. The user writes the solution in csharp/<slug>/ and runs `dotnet test` / `dotnet watch test` themselves.
3. `/checkmate [slug]` (user-only skill, .claude/skills/checkmate): turns conversation logging on for csharp/<slug>/ (default: the exercise whose solution file was modified most recently) and keeps it on for every later turn of the session. Claude reads README.md + the solution, runs `dotnet test`, and gives hints only. Once all tests pass, Claude runs the Optimization Review (proactive questions first, alternatives only after the user answers). Claude never submits or commits here.
4. `/stalemate [slug]` (user-only skill, .claude/skills/stalemate) ends the exercise. The inline script .claude/scripts/finish.py runs, in order, and stops at the first failing step (logging stays on so the user can keep fixing): `dotnet test` must pass locally → `exercism submit <solution files>` → `git commit` of csharp/<slug>/ only (message "Solve csharp/<slug>", includes conversation.md) → logging off. The /stalemate turn itself is not logged. `exercism submit` only prints the solution URL; the server-side result is on the website, so if it is wrong the user fixes the solution, runs /checkmate again, then /stalemate to resubmit (a second commit is fine).
5. Then the user names the next exercise: back to step 1.

• conversation.md lives in csharp/<slug>/ and is written only by the Stop hook .claude/hooks/log-conversation.py. Do NOT write or edit it yourself. On every /checkmate turn the hook also snapshots the current solution file(s) as a "### User Solution (<file>)" ```csharp block before "### User".
• The logging switch is a state file (~/.cache/solve-exercism-log-state.json, keyed by session id), not text matching. A new session starts with logging off. Never run logctl.py or finish.py yourself: the harness runs them when the user types the skills. Shared code: .claude/scripts/exercise_common.py.
• submit and commit are outward-facing and only happen through /stalemate, which only the user can trigger. Never run `exercism submit` or commit exercise folders on your own.
• finish.py commits only csharp/<slug>/. Other repo files (.claude/, global.json, README.md, .gitignore) are committed separately, when the user asks.

Open items (decide with the user as they come up)

• Whether to add a hook that blocks edits to *Tests.cs (currently only a rule in this file).
• Verify against a real submit: what `exercism submit` prints, and whether anything must be done on the website afterwards (e.g. marking the exercise complete). Update this file after the first real /stalemate.
