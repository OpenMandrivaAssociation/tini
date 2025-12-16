%undefine _debugsource_packages

Name:		tini
Version:	0.19.0
Release:	1
Source0:	https://github.com/krallin/tini/archive/refs/tags/v%{version}.tar.gz
Source1000:	%{name}.rpmlintrc
Summary:	Minimalistic init system for use in containers
URL:		https://github.com/krallin/tini
License:	MIT
Group:		System
BuildRequires:	cmake
BuildRequires:	glibc-static-devel
BuildSystem:	cmake

%patchlist
%(cd %{_sourcedir} && ls -1 [0-9][0-9][0-9][0-9]-*.patch)

%description
Tini is the simplest init you could think of.

All Tini does is spawn a single child (Tini is meant to be run in a
container), and wait for it to exit all the while reaping zombies
and performing signal forwarding.

%package static
Summary:	Statically linked version of the tini container init system
Group:		System

%description static
Statically linked version of the tini container init system

Tini is the simplest init you could think of.

All Tini does is spawn a single child (Tini is meant to be run in a
container), and wait for it to exit all the while reaping zombies
and performing signal forwarding.

This version is statically linked for use in minimalistic containers that
don't even include a libc.

%install
mkdir -p %{buildroot}%{_bindir}/
install -c -m 755 _OMV_rpm_build/tini _OMV_rpm_build/tini-static %{buildroot}%{_bindir}/

%files
%{_bindir}/tini

%files static
%{_bindir}/tini-static
