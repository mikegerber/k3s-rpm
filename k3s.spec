# renovate: datasource=github-releases depName=k3s-io/k3s versioning=loose
%global k3s_upstream_version v1.37.4+k3s1

%global k3s_version %{lua:
  local v = rpm.expand("%{k3s_upstream_version}")
  print(v:match("^v(.+)"))
}

Name:           k3s
Version:        %{k3s_version}
Release:        1%{?dist}
Summary:        Lightweight Kubernetes

License:        Apache-2.0
URL:            https://k3s.io
ExclusiveArch:  x86_64 aarch64


Source0:  https://github.com/k3s-io/k3s/releases/download/%{k3s_upstream_version}/k3s#/k3s-%{k3s_upstream_version}-amd64
Source4:  https://github.com/k3s-io/k3s/releases/download/%{k3s_upstream_version}/k3s-arm64#/k3s-%{k3s_upstream_version}-arm64
Source10: https://github.com/k3s-io/k3s/releases/download/%{k3s_upstream_version}/sha256sum-amd64.txt#/sha256sum-%{k3s_upstream_version}-amd64.txt
Source11: https://github.com/k3s-io/k3s/releases/download/%{k3s_upstream_version}/sha256sum-arm64.txt#/sha256sum-%{k3s_upstream_version}-arm64.txt

Source1:        k3s.service
Source2:        k3s.sysconfig

Source3:  https://raw.githubusercontent.com/k3s-io/k3s/refs/heads/main/LICENSE

%ifarch x86_64
%global k3s_binary_source %{SOURCE0}
%else
%ifarch aarch64
%global k3s_binary_source %{SOURCE4}
%endif
%endif

Requires:       k3s-selinux
Requires:       systemd

BuildRequires:  coreutils
BuildRequires:  gawk
BuildRequires:  systemd-rpm-macros


%description
K3s is a lightweight, fully compliant Kubernetes distribution designed
for production workloads in resource-constrained environments, edge
computing, development, and single-node installations.


%prep
# Verify both release binaries against their upstream checksum files.
verify_checksum() {
    binary=$1
    checksums=$2
    upstream_name=$3
    expected=$(awk -v name="$upstream_name" '$2 == name { print $1 }' "$checksums")
    actual=$(sha256sum "$binary" | awk '{ print $1 }')

    if [ -z "$expected" ]; then
        echo "Could not find checksum for $upstream_name in $checksums" >&2
        return 1
    fi

    if [ "$expected" != "$actual" ]; then
        echo "Checksum mismatch for $upstream_name:" >&2
        echo "  expected: $expected" >&2
        echo "  actual:   $actual" >&2
        return 1
    fi
}

verify_checksum %{SOURCE0} %{SOURCE10} k3s
verify_checksum %{SOURCE4} %{SOURCE11} k3s-arm64

cp %{SOURCE3} LICENSE


%build
# Nothing to build.


%install
install -Dpm0755 %{k3s_binary_source} %{buildroot}%{_bindir}/k3s

ln -s k3s %{buildroot}%{_bindir}/kubectl
ln -s k3s %{buildroot}%{_bindir}/crictl
ln -s k3s %{buildroot}%{_bindir}/ctr

install -Dpm0644 %{SOURCE1} %{buildroot}%{_unitdir}/k3s.service
install -Dpm0600 %{SOURCE2} %{buildroot}%{_sysconfdir}/sysconfig/k3s
install -d %{buildroot}%{_sysconfdir}/rancher/k3s


%check
# Check that the installed binary is runnable and returns the correct version.
%{buildroot}%{_bindir}/k3s --version | grep 'version %{k3s_upstream_version}'


%post
%systemd_post k3s.service


%preun
%systemd_preun k3s.service


%postun
%systemd_postun_with_restart k3s.service


%files
%{_bindir}/k3s
%{_bindir}/kubectl
%{_bindir}/crictl
%{_bindir}/ctr
%{_unitdir}/k3s.service
%config(noreplace) %{_sysconfdir}/sysconfig/k3s
%dir %{_sysconfdir}/rancher
%dir %{_sysconfdir}/rancher/k3s
%license LICENSE


%changelog
* Sat Dec 19 2026 Mike Gerber <mike@mike-gerber.de> - 1.37.4+k3s1-1
- Update to 1.37.4+k3s1-1

* Sat Dec 05 2026 Mike Gerber <mike@mike-gerber.de> - 1.37.3+k3s1-3
- Update to 1.37.3+k3s1
- Include binaries and checksums for both architectures in the source RPM
- Verify both binaries before building the source RPM

* Mon Nov 16 2026 Mike Gerber <mike@mike-gerber.de> - 1.37.2+k3s1-2
- Bump to 1.37.2+k3s1
- Install kubectl, crictl, ctr symlinks

* Tue Oct 06 2026 Mike Gerber <mike@mike-gerber.de> - 1.37.1+k3s1-1
- Revert to using the upstream version scheme
- Add LICENSE

* Tue Oct 06 2026 Mike Gerber <mike@mike-gerber.de> - 1.36.5-1.k3s1
- Initial package
