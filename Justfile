#!/usr/bin/env -S just --justfile

default: build

sources:
  spectool -g k3s.spec

verify: sources
  # Verify sources before creating the SRPM; -bs skips %prep and -ba runs it later.
  rpmbuild -bp k3s.spec --define "_sourcedir $(pwd)"

srpm: verify
  rpmbuild -bs k3s.spec --define "_sourcedir $(pwd)"

build: verify
  rpmbuild -ba k3s.spec --define "_sourcedir $(pwd)"
