# ucucraft/.github

Organization-wide files for [UCUCraft](https://github.com/ucucraft).

- [`profile/README.md`](profile/README.md) is the page shown on the organization's GitHub profile.
- [`NAVIGATION.md`](NAVIGATION.md) is the map of all the repos: where each kind of change lives and every document across them.

Keep both current when a repo is added, renamed or retired, or when a document moves. The detailed cross-repo contracts and versions live in the [repository map](https://github.com/ucucraft/ucucraft-map/blob/main/WORKSPACE_MAP.md) in ucucraft-map.

## Issue templates

`.github/ISSUE_TEMPLATE/` holds the issue forms every repo in the organization uses, unless it has its own: **Bug**, **Feature** and **Testing**. Each sets the matching label and issue type. Blank issues are off. The `bug`, `feature` and `testing` labels exist in every repo.

## Testing and known bugs

Each plugin repo, the map and the wiki keep a `TESTING.md` with two lists: **Known bugs** and **To test**. Every entry is one GitHub issue of the matching type. After adding entries, run `python3 scripts/sync_issues.py <path to the repo checkout>` (add `--dry-run` to preview). It opens the missing issues and writes their numbers after the headings, so it never opens one twice. When an issue is closed, remove its entry.
