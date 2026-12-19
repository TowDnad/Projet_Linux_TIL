#!/usr/bin/env bash

set -euo pipefail

script="$(cd "$(dirname "$0")" && pwd)/next_version.sh"

tmp_dir=$(mktemp -d)

trap 'rm -rf "$tmp_dir"' EXIT

cd "$tmp_dir"

git init -q

git config user.name "MarketPulse Test"
git config user.email "test@example.com"
git config commit.gpgsign false

git commit --allow-empty -qm "feat: initial application"

test "$(bash "$script")" = "0.1.0"
echo "Initial version test passed"

git tag 0.1.0

git commit --allow-empty -qm "feat: add dashboard"

test "$(bash "$script")" = "0.2.0"
echo "Minor version test passed"

git tag 0.2.0

git commit --allow-empty -qm "fix: correct calculation"

test "$(bash "$script")" = "0.2.1"
echo "Patch version test passed"

git tag 0.2.1

git commit --allow-empty -qm "docs: update README"

test -z "$(bash "$script")"
echo "Documentation commit test passed"

git commit --allow-empty -qm "feat!: change application interface"

test "$(bash "$script")" = "1.0.0"
echo "Major version test passed"

echo "All semantic versioning tests passed."
