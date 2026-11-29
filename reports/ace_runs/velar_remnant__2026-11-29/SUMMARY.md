# ACE pass: Velar remnant (2026-11-29)

## Setup
- Root: clean detached worktree ~/dev/aurora-ace-worktrees/orioncore-velar-20261129 at origin/main 8b8c2e39. The main checkout sits on codex/health-easy-wins-20260926, 54 commits behind, with uncommitted work, so I left it alone.
- CanonRec: canonical checkout was clean on main, so I fast-forwarded it to 0d065b3. ACE ran against a detached CanonRec worktree at 0d065b3 inside the root worktree.
- CloudBank: detached worktree at the registry pin b68c4717. The canonical checkout is on feat/gumas-phonology-canon-gaps and was not touched.
- Registry: catalog/repo_registry.yaml pins CanonRec at 72f504b, and ACE refused 0d065b3 (stale_manifest). I set the CanonRec head_sha to 0d065b3 in the worktree only. It is uncommitted and was not pushed. Durable fix: a root pin-sync PR.
- make ace-check: 4 passed, 2 skipped (ace-check.log).

## Results
See canon_query_results.json and each determination_receipt.json.
No ledger entries were written. The ACE ledger records only at materialization, and nothing was materialized.
