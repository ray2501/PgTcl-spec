#
# spec file for package PgTcl
#
# Copyright (c) 2024 SUSE LLC
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

Name:           PgTcl
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  gcc
BuildRequires:  postgresql-devel
BuildRequires:  tcl-devel
Summary:        Tcl Client Library for PostgreSQL
License:        BSD-3-Clause
Version:        3.1.1
Release:        0
URL:            https://github.com/flightaware/Pgtcl
Source0:        Pgtcl-%version.tar.gz
BuildRoot:      %{_tmppath}/%{name}-%{version}-build

%description
This package contains the libpgtcl client library as a loadable Tcl
package. It is needed to access PostgreSQL databases from Tcl scripts.

%prep
%autosetup -n Pgtcl-%version

%build
CFLAGS=-DUSE_INTERP_ERRORLINE
autoconf
%configure \
    --libdir=%tcl_archdir \
	--with-tcl=%_libdir \
	--with-postgres-include=%_includedir/pgsql \
%ifarch x86_64
        --enable-64bit=yes \
%endif
	--with-postgres-lib=%_libdir
make %{?_smp_mflags}

%install
make install-binaries install-libraries PKG_HEADERS=  DESTDIR=%buildroot

%files
%defattr(-,root,root,-)
%doc ChangeLog README.md README.async TODO
%doc doc/PGTCL-NOTES doc/libpgtcl.pdf doc/html
%tcl_archdir

%changelog

