#!/usr/bin/env -S just --justfile

default: build

build:
  spectool -g k3s.spec
  # Verify sources before the SRPM is created via -bp; -ba runs %prep later.
  rpmbuild -bp k3s.spec --define "_sourcedir $(pwd)"
  rpmbuild -ba k3s.spec --define "_sourcedir $(pwd)"
