Name:           conmon
Version:        2.1.13
Release:        1%{?dist}
Summary:        Container monitoring and management
Summary(ru):    Мониторинг и управление контейнерами
License:        Apache-2.0
URL:            https://github.com/containers/conmon/

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://github.com/containers/%{name}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  git
BuildRequires:  glib-devel
BuildRequires:  go-md2man
BuildRequires:  libseccomp-devel
BuildRequires:  systemd-devel

Requires:       libseccomp
Requires:       systemd

%description
conmon is a container monitoring utility used by runtimes such as Podman and CRI-O. It is responsible
for tracking container state, managing aspects of the container lifecycle, and handling log forwarding.
It helps with diagnostics and debugging by providing detailed runtime information.

%description -l ru
conmon — утилита мониторинга контейнеров, используемая такими системами, как Podman и CRI-O. Она
отслеживает состояние контейнеров, участвует в управлении их жизненным циклом и передаче логов.
conmon помогает в диагностике и отладке, предоставляя детальную информацию о работе контейнеров.

%prep
%autosetup -p1

%build
make %{?_smp_mflags} DEBUGFLAG="-g" bin/conmon
make %{?_smp_mflags} GOMD2MAN=go-md2man -C docs

%install
make %{?_smp_mflags} PREFIX=%{buildroot}%{_prefix} install.bin install.crio
make %{?_smp_mflags} PREFIX=%{buildroot}%{_prefix} -C docs install

%files
%defattr(-,root,root,-)
%license LICENSE
%doc README.md
%dir %{_libexecdir}/crio
%{_bindir}/%{name}
%{_libexecdir}/crio/%{name}
%{_mandir}/man8/%{name}.8.gz

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 2.1.13-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
