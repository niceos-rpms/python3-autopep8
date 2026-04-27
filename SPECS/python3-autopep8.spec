Name:           python3-autopep8
Version:        2.3.1
Release:        1%{?dist}
Summary:        A tool that automatically formats Python code to conform to the PEP 8 style guide
Summary(ru):    Автоматический форматтер кода для Python в соответствии с PEP 8

License:        MIT
URL:            https://pypi.python.org/pypi/autopep8
Source0:        https://files.pythonhosted.org/packages/6c/52/65556a5f917a4b273fd1b705f98687a6bd721dbc45966f0f6687e90a18b0/autopep8-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-toml
BuildRequires:  python3-xml

%if 0%{?with_check}
BuildRequires:  python3-pycodestyle
BuildRequires:  python3-pytest
BuildRequires:  python3-tools
%endif

Requires:       python3
Requires:       python3-pycodestyle
Requires:       python3-toml
Requires:       python3-tools

%description
autopep8 automatically formats Python code to conform to the PEP 8 style guide.
It uses pycodestyle to detect style issues and applies safe fixes to improve
readability and maintainability.

%description -l ru
autopep8 автоматически форматирует код Python в соответствии со стандартом PEP 8.
Инструмент использует pycodestyle для выявления нарушений стиля и применяет
безопасные исправления, улучшая читаемость и сопровождаемость кода.

%prep
%autosetup -p1 -n autopep8-%{version}

%build
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
pip3 install --ignore-installed --no-deps --root=%{buildroot} --no-index --no-user --find-links=dist autopep8
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%if 0%{?with_check}
%check
%pytest -v
%endif

%files
%{_bindir}/autopep8
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.3.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
