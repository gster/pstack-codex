### Worktree cleanup

Run the sibling `scripts/worktree-audit.sh -b <verified base> <repo>` and inspect Git status, ancestry, branch refs and PR status. Cross-check active and pinned work through available project chat tools and the operator's named exclusions. The script cannot determine chat ownership. Hold any candidate with unknown ownership, unique commits, a live task, a dirty index, modified files or untracked work.

Present the exact proposed paths. Remove only authorized, verified clean worktrees with `git worktree remove <path>`. Inspect any refusal before proceeding. Re-list worktrees and report retained paths and the reason for each. Limit cleanup to the requested repository.
