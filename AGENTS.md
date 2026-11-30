# Push workflow

When the user says "push" or "push changes", they mean commit the completed
changes and push to https://github.com/CrusherD2/smash-ultimate-blender,
branch `animation-workflow`. Do not ask for the repository again.

- Inspect the diff first, run relevant tests, and commit only the intended work.
  Do not include unrelated edits, secrets, `.gg/`, caches, test output, or local
  native binaries unless those binaries are explicitly part of the request.
- This installed Blender addon folder may have no `.git` directory. In that
  case clone the repository into a separate temporary checkout, compare local
  files with the remote, and copy only reviewed changes into that checkout.
  Preserve remote-only work and do not replace the installed folder or copy
  the whole local directory blindly. Do not force-push or change Git identity.
- When a version bump is requested, update `bl_info['version']` in
  `__init__.py` and add matching user-facing notes at the top of `CHANGELOG.md`.
  Do not bump again merely because another push was requested. Create tags or
  GitHub releases only if requested.
- Use `gh` to check repository access. If authentication fails, ask the user
  to run `gh auth login`; never copy or print credentials.
- Run relevant Blender tests using `tests/run_blender_test.py` with the local
  Blender executable. On Windows use `PYTHONIOENCODING=utf-8` for test output.
  Run `python tests/test_changelog.py` for changelog changes. Report checks that
  could not run, and verify the remote branch contains the pushed commit.
