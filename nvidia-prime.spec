Name:           nvidia-prime
Version:        1.0
Release:        7%{?dist}
Summary:        NVIDIA PRIME Render Offload utility
License:        0BSD
URL:            https://gitlab.archlinux.org/archlinux/packaging/packages/nvidia-prime
Source0:        prime-run
Source1:        LICENSE

BuildArch:      noarch
BuildRequires:  coreutils
Requires:       bash
# Accept the current and supported legacy RPM Fusion driver branches.
# These are runtime dependencies; the driver is not needed to build this package.
Requires:       (xorg-x11-drv-nvidia or xorg-x11-drv-nvidia-580xx or xorg-x11-drv-nvidia-470xx)
Conflicts:      prime-run

%description
Provides the prime-run script to launch applications on the NVIDIA
discrete GPU using PRIME Render Offload.

%prep
%setup -q -c -T
cp -p %{SOURCE0} prime-run
cp -p %{SOURCE1} LICENSE

%build
# Nothing to compile.

%install
install -Dpm 0755 prime-run %{buildroot}%{_bindir}/prime-run

%files
%license LICENSE
%{_bindir}/prime-run

%changelog
* Mon Nov 09 2026 Vertigo.Red - 1.0-7
- Declare coreutils as a build dependency
- Prepare a separate source directory for Fedora 44, 45 and Rawhide builds
- Install and own the license directory through the license directive
- Preserve the prime-run script and RPM Fusion runtime dependencies

* Sat Jul 04 2026 Dmitry <you@example.com> - 1.0-6
- Initial Fedora packaging, from Arch Linux nvidia-prime 1.0-6
