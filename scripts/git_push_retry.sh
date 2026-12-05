#!/usr/bin/env bash
# Push the commit a workflow just made; if another workflow pushed to main in the meantime, rebase and try again.
# (Several episodes are built in parallel since 2026-12-05, so "fetch first" rejections happen.)
for i in 1 2 3 4 5 6; do
  git pull --rebase -q && git push -q && exit 0
  sleep $((RANDOM % 12 + 4))
done
echo "push failed after 6 tries" >&2
exit 1
