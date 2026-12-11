# Contributing

Thank you for helping keep the companion code accurate, portable, and useful to readers.

## Before opening a change

1. Open an issue for architectural changes or new dependencies.
2. Keep the default path deterministic, offline, and free of paid services.
3. Add a regression test for every corrected behavior.
4. Run `./verify.sh` and include the result in the pull request.
5. Update the relevant chapter README when code or output changes.

## Book and code agreement

Printed requests, responses, errors, and command output must come from a recorded run of the matching repository version. Do not hand-edit captures to create a cleaner result. Mark omissions, scrub credentials and local paths, and record the command and environment that produced the output.

## Compatibility

Public contracts should remain small, versioned, and implementation-neutral. Provider-specific capabilities may use explicit extension fields or adapters. Do not hide a lost capability behind a successful interface check.

## Commit and pull-request scope

Prefer one concept per change. A good pull request explains:

- which property or chapter it supports;
- what behavior changed;
- how the change is verified;
- whether it affects a chapter tag, capture, or manuscript statement.
