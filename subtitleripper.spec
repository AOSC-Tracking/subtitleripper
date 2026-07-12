%define name		subtitleripper
%define dirname		subtitleripper
%define version		0.3
%define release		3
%define builddir	$RPM_BUILD_DIR/%{dirname}
%define prefixdef	/usr

# If you don't like the prefix '/usr' you can override it like this:
# rpm -ba|--rebuild --define 'prefix /usr/local'
%{?!prefix:%define prefix %{prefixdef}}

Name:		%{name}
Version:	%{version}
Release:	%{release}
Vendor:		Generic
Packager:	Florin Andrei <florin@andrei.myip.org>
URL:		http://subtitleripper.sourceforge.net/
Source:		%{name}-%{version}-%{release}.tgz
Group:		Applications/Multimedia
License:	GPL
Provides:	subtitleripper
BuildRoot:	%{_tmppath}/%{dirname}
Requires:	transcode
Summary:	DVD subtitle ripper

%description
DVD subtitle ripper based on transcode

%prep
%setup -n %{dirname}

%build
export CFLAGS="$RPM_OPT_FLAGS"
export CPPFLAGS="$RPM_OPT_FLAGS"
make

%install
[ -n "$RPM_BUILD_ROOT" -a "$RPM_BUILD_ROOT" != / ] && rm -rf "$RPM_BUILD_ROOT"
mkdir -p %{buildroot}%{prefix}/bin
install -m 755 pgm2txt %{buildroot}%{prefix}/bin/
install -m 755 srttool %{buildroot}%{prefix}/bin/
install -m 755 subtitle2pgm %{buildroot}%{prefix}/bin/
install -m 755 subtitle2vobsub %{buildroot}%{prefix}/bin/

%clean
[ -n "$RPM_BUILD_ROOT" -a "$RPM_BUILD_ROOT" != / ] && rm -rf "$RPM_BUILD_ROOT"

%files
%defattr(0755, root, root)
%{prefix}/bin/pgm2txt
%{prefix}/bin/srttool
%{prefix}/bin/subtitle2pgm
%{prefix}/bin/subtitle2vobsub

%defattr(-, root, root)
%doc ChangeLog README README*

%changelog
* Fri Jan 31 2003 Florin Andrei <florin@andrei.myip.org>
- first version, 0.3-1




