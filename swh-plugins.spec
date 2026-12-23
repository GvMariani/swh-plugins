%define gitdate 20240523

Summary: A set of audio plugins for LADSPA
Name: swh-plugins
Version: 0.4.17
Release: 4
License: GPL-2.0-or-later
Group: Sound
Url: https://github.com/swh/ladspa/
# Source was moved from plugin.org.uk to github
#https://plugin.org.uk/
# Use a head snapshot to pick up 11 years of fixes
#Source0: https://github.com/swh/ladspa/releases/tag/ladspa-%%{version}.tar.gz
Source0:	ladspa-%{version}.tar.xz
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	make
BuildRequires:	perl-XML-Parser
BuildRequires:	slibtool
BuildRequires:	gettext-devel
BuildRequires:	ladspa-devel 
BuildRequires:	pkgconfig(fftw3)

%description
A set of audio plugins for LADSPA (see https://plugin.org.uk/ for more
details).

%files -f %{name}.lang
%doc README ChangeLog AUTHORS
%{_libdir}/ladspa/*.so
%dir %{_datadir}/ladspa/
%dir %{_datadir}/ladspa/rdf/
%{_datadir}/ladspa/rdf/*.rdf


#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n ladspa-%{version}


%build
./autogen.sh
%configure
%make_build CFLAGS="%{optflags} -fPIC"


%install
%make_install

%find_lang %{name}
