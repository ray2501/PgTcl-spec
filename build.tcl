#!/usr/bin/tclsh

set arch "x86_64"
set base "Pgtcl-3.3.2"
set fileurl "https://github.com/flightaware/Pgtcl/archive/refs/tags/v3.3.2.tar.gz"

set var [list curl -L $fileurl -o $base.tar.gz]
exec >@stdout 2>@stderr {*}$var

if {[file exists build]} {
    file delete -force build
}

file mkdir build/BUILD build/RPMS build/SOURCES build/SPECS build/SRPMS
file copy -force $base.tar.gz build/SOURCES

set buildit [list rpmbuild --target $arch --define "_topdir [pwd]/build" -bb PgTcl.spec]
exec >@stdout 2>@stderr {*}$buildit

# Remove our source code
file delete $base.tar.gz
