# Release process

RepoLens uses [Semantic Versioning](https://semver.org/). Before 1.0, minor versions may contain
breaking changes; they are listed in the changelog.

1. Make sure `main` is green in CI.
2. Update `CHANGELOG.md`: move entries from *Unreleased* to the new version with today's date.
3. Bump the version in `core/pyproject.toml` and `core/src/repolens/__init__.py`
   (from Phase 3 on also `app/package.json` and `app/src-tauri/tauri.conf.json`).
4. Commit: `chore(release): vX.Y.Z`, then tag: `git tag -a vX.Y.Z -m "vX.Y.Z"` and push the tag.
5. The release workflow (added in Phase 7) builds installers for Windows, macOS and Linux, attaches
   them to a draft GitHub Release and publishes checksums.
6. Check the draft (install it on at least one OS), then publish it.
