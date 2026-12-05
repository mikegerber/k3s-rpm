## Building the RPM

On a Fedora system:

```
just build
```

This yields the RPMs in your `~/rpmbuild/RPMS` directory by default.
The source RPM contains the upstream binaries and checksums for both x86_64
and aarch64, so it can be rebuilt on either architecture.
The build runs `%prep` first to verify both checksums before creating the
source RPM. A direct `rpmbuild -bs` does not run `%prep` or verify them.
Run `just srpm` to download and verify the sources and build only the source
RPM; the GitHub workflow uses the same recipe.

Pushing a tag such as `v1.37.3+k3s1-3` builds the RPMs and creates a GitHub
release after checking that every package's version and release match the tag
without its leading `v` and excluding RPM distribution suffixes such as `.fc45`
and `.el10`. The source and binary RPMs are attached to the release.


## Updating

Updates to the RPM are handled by Renovate. It updates the `k3s_version` in the spec via a PR on
GitHub.
