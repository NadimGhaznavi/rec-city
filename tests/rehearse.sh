#!/usr/bin/env bash
# Use only temporary repositories and a local bare origin. No live tracking.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_ALLOW_PROTOCOL=file
git init -q --bare -b main "$scratch/remote"
git init -q -b main "$scratch/site"
cd "$scratch/site"
git config user.name "Release Test"
git config user.email "test@example.invalid"
git remote add origin "$scratch/remote"
mkdir scripts
cp "$root/scripts/new-release.sh" scripts/
printf '# Changelog\n\n## [Unreleased]\n\n### Summary\n\nFixture.\n' > CHANGELOG.md
git add scripts CHANGELOG.md
git commit -qm 'Test baseline'
git push -q origin main
git branch dev
git switch -qc feat/maint-0.1.0
release=scripts/new-release.sh
reject() {
    if output=$("$release" 0.1.0 Test 2>&1); then exit 1; fi
    [[ "$output" == *"$1"* ]]
}
reject "Missing release checkpoint"
"$release" --record-checkpoint "$(git rev-parse HEAD)" "First fixture"
git commit --allow-empty -qm 'Changed candidate'
reject "stale release checkpoint"
"$release" --record-checkpoint "$(git rev-parse HEAD)" "Second fixture"
printf 'y\n' | script -qec "$release 0.1.0 Test" /dev/null
[[ $(git branch --show-current) == feat/maint-0.1.1 ]]
[[ $(git cat-file -t v0.1.0) == tag ]]
[[ $(git tag -l --format='%(subject)' v0.1.0) == 'Release 0.1.0: Test' ]]
for ref in main dev origin/main origin/dev v0.1.0; do
    [[ $(git rev-parse HEAD) == "$(git rev-parse "$ref^{commit}")" ]]
done
grep -F '## [0.1.0] - ' CHANGELOG.md
[[ -z $(git status --porcelain) ]]
echo "Release rehearsal passed"
