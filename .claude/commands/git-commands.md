---
description: Git and GitHub CLI (gh) command list for this repo
---

Show this list for the user (or use it to run the git/gh command they ask for). Default branch: `main`. Remote: `origin`.

## Status & history
| Command | Purpose |
|---|---|
| `git status -s` | Short working-tree status |
| `git diff` / `git diff --staged` | Unstaged / staged changes |
| `git log --oneline -10` | Last 10 commits |
| `git log --oneline -- <file>` | History of one file |
| `git blame <file>` | Who changed each line |

## Commit
| Command | Purpose |
|---|---|
| `git add <file>` | Stage a file |
| `git add -A` | Stage everything (check `git status` first) |
| `git commit -m "msg"` | Commit staged changes |
| `git restore <file>` | Discard unstaged changes to a file |
| `git restore --staged <file>` | Unstage a file |
| `git commit --amend` | Edit last commit (only if not pushed) |

## Branches
| Command | Purpose |
|---|---|
| `git branch` | List local branches |
| `git switch -c <name>` | Create and switch to a branch |
| `git switch main` | Switch to main |
| `git merge <branch>` | Merge branch into current |
| `git branch -d <name>` | Delete merged branch |

## Sync with GitHub
| Command | Purpose |
|---|---|
| `git fetch` | Download remote changes, don't merge |
| `git pull` | Fetch and merge into current branch |
| `git push` | Push current branch |
| `git push -u origin <branch>` | First push of a new branch |
| `git remote -v` | Show remote URLs |

## Stash
| Command | Purpose |
|---|---|
| `git stash` | Shelve uncommitted changes |
| `git stash list` | List stashes |
| `git stash pop` | Re-apply latest stash |

## GitHub CLI (`gh`)
| Command | Purpose |
|---|---|
| `gh auth status` | Check login |
| `gh repo view --web` | Open repo in browser |
| `gh pr create --fill` | Open PR from current branch |
| `gh pr list` | List open PRs |
| `gh pr view <n>` / `gh pr diff <n>` | Read a PR |
| `gh pr checkout <n>` | Check out a PR locally |
| `gh pr merge <n> --squash` | Squash-merge a PR |
| `gh issue list` / `gh issue create` | List / create issues |

## Undo (destructive — confirm first)
| Command | Purpose |
|---|---|
| `git reset --soft HEAD~1` | Undo last commit, keep changes staged |
| `git reset --hard HEAD` | Discard **all** uncommitted changes |
| `git revert <sha>` | New commit that undoes `<sha>` (safe after push) |
| `git push --force-with-lease` | Overwrite remote branch (avoid on `main`) |
