#!/usr/bin/env bash

set -euo pipefail

last_tag() {
    local tag

    while IFS= read -r tag; do
        if [[ "$tag" =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$ ]]; then
            echo "$tag"
            return
        fi
    done < <(git tag --merged HEAD --sort=-version:refname)
}

commits_since() {
    if [ -z "$1" ]; then
        git log --format='%s%n%b'
    else
        git log "$1..HEAD" --format='%s%n%b'
    fi
}

bump_type() {
    local log

    log=$(cat)

    if grep -Eq '^[a-z]+(\([^)]*\))?!:|^BREAKING CHANGE:' <<< "$log"; then
        echo "major"
    elif grep -Eq '^feat(\([^)]*\))?:' <<< "$log"; then
        echo "minor"
    elif grep -Eq '^fix(\([^)]*\))?:' <<< "$log"; then
        echo "patch"
    else
        echo "none"
    fi
}

next_version() {
    local major minor patch

    IFS=. read -r major minor patch <<< "$1"

    case "$2" in
        major)
            echo "$((major + 1)).0.0"
            ;;
        minor)
            echo "$major.$((minor + 1)).0"
            ;;
        patch)
            echo "$major.$minor.$((patch + 1))"
            ;;
    esac
}

main() {
    local last type next

    last=$(last_tag)
    type=$(commits_since "$last" | bump_type)

    if [ "$type" = "none" ]; then
        echo "No release required." >&2
        return 0
    fi

    next=$(next_version "${last:-0.0.0}" "$type")

    echo "$next"
}

main "$@"
