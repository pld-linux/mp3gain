Summary:	Analyzes and losslessly adjusts MP3 files to a specified target volume
Summary(pl.UTF-8):	Analiza i bezstratne dostrojenie plików MP3 do zadanej głośności
Name:		mp3gain
Version:	1.6.2
Release:	1
License:	LGPL
Group:		Applications/Sound
Source0:	https://downloads.sourceforge.net/mp3gain/%{name}-%(echo %{version} | tr . _)-src.zip
# Source0-md5:	013551d985f517d9f0d767ee51366f1b
Patch0:		%{name}-Makefile.patch
# CVE-2018-10777, CVE-2019-18359, CVE-2023-49356; from Debian/openSUSE
Patch1:		%{name}-security.patch
URL:		https://mp3gain.sourceforge.net/
BuildRequires:	libmpg123-devel
BuildRequires:	unzip
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
MP3Gain analyzes and losslessly adjusts mp3 files to a specified
target volume. It does not simply do peak amplitude normalization.
Instead, it performs statistical analysis to determine how loud the
file actually sounds to the human ear.

%description -l pl.UTF-8
MP3Gain analizuje i bezstratnie dostraja pliki mp3 do zadanej
głośności. Nie przeprowadza zwykłej normalizacji poziomu szczytowego.
Przeprowadza za to analizę statystyczną w celu określenia jak głośno
tak naprawdę plik brzmi dla ludzkiego ucha.

%prep
%setup -q -c
%patch -P0 -p1
%patch -P1 -p1

%build
%{__make} \
	CC="%{__cc}" \
	CFLAGS="%{rpmcppflags} %{rpmcflags}" \
	LDFLAGS="%{rpmcflags} %{rpmldflags}"

%install
rm -rf $RPM_BUILD_ROOT

install -d $RPM_BUILD_ROOT%{_bindir}
install mp3gain $RPM_BUILD_ROOT%{_bindir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/mp3gain
