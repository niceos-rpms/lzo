Name:           lzo
Version:        2.10
Release:        1%{?dist}
Summary:        LZO compression library
Summary(ru):    Сжимающая библиотека LZO

License:        GPL-2.0-or-later
URL:            http://www.oberhumer.com/opensource/lzo/
Source0:        http://www.oberhumer.com/opensource/lzo/download/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  zlib-devel

%description
LZO is a data compression library designed for very fast compression and
decompression with low overhead. It is used in a variety of applications where
speed is critical and provides multiple compression algorithms that can be
integrated into different software projects.

%description -l ru
LZO — библиотека сжатия данных, ориентированная на очень высокую скорость сжатия и
распаковки при минимальных накладных расходах. Она используется в приложениях, где
важна производительность, и может быть интегрирована в различные программные проекты.

%package minilzo
Summary:        Minimal version of the LZO data compression library
Summary(ru):    Минимальная версия библиотеки LZO для сжатия данных

%description -n %{name}-minilzo
This subpackage provides a minimal implementation of LZO compression and
decompression functions intended for embedding into other programs.

%description -l ru -n %{name}-minilzo
minilzo — уменьшенная версия LZO, содержащая минимальную реализацию функций сжатия
и распаковки, предназначенную для встраивания в другие программы с минимальными
зависимостями.

%package devel
Summary:        Development files for applications using LZO
Summary(ru):    Файлы разработки для приложений, использующих LZO
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-minilzo = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains development files for LZO, including headers, the
linkable library symlinks, pkg-config metadata, and developer documentation.

%description -l ru -n %{name}-devel
Подпакет devel содержит файлы разработки LZO: заголовочные файлы, библиотеки для
линковки, метаданные pkg-config и документацию для разработчиков.

%prep
%autosetup -p1

# RU: Отмечаем asm-файлы как не требующие execstack (как в исходном spec).
# EN: Mark asm files as not requiring execstack (as in the original spec).
for i in asm/i386/src_gas/*.S; do
  echo '.section .note.GNU-stack,"",@progbits' >> $i
done

%build
%configure --disable-dependency-tracking --disable-static --enable-shared
%make_build

gcc %{optflags} -fpic -Iinclude/lzo -o minilzo/minilzo.o -c minilzo/minilzo.c
gcc -g -shared -o libminilzo.so.0 -Wl,-soname,libminilzo.so.0 minilzo/minilzo.o

%install
%make_install

install -m 0755 libminilzo.so.0 %{buildroot}%{_libdir}
ln -s libminilzo.so.0 %{buildroot}%{_libdir}/libminilzo.so
install -p -m 0644 minilzo/minilzo.h %{buildroot}%{_includedir}/lzo

%check
make check test %{?_smp_mflags}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%post minilzo -p /sbin/ldconfig
%postun minilzo -p /sbin/ldconfig

%files
# RU: Разделяемая библиотека — корректные атрибуты исполняемости.
# EN: Shared library — ensure proper executable attributes.
%attr(0755,root,root) %{_libdir}/liblzo2.so.*

%files minilzo
%doc minilzo/README.LZO
%attr(0755,root,root) %{_libdir}/libminilzo.so.0

%files devel
%doc doc/LZOAPI.TXT doc/LZO.FAQ doc/LZO.TXT
%{_includedir}/lzo
%{_libdir}/lib*lzo*.so
%{_libdir}/pkgconfig/lzo2.pc
%{_datadir}/doc/lzo/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.10-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
