# nextcloud needs rpath to find its helper libraries in libdir/nextcloud
%global dont_remote_rpath 1

%define oldlibname %mklibname nextcloudsync 2
%define libname %mklibname nextcloudsync
%define devname %mklibname nextcloudsync -d

Summary:	Client for the NextCloud cloud storage system
Name:		nextcloud-client
Version:	35.0.7
Release:	1
License:	GPLv2+
Group:		Graphical desktop/KDE
Url:		https://github.com/nextcloud/desktop
Source0:	https://github.com/nextcloud/desktop/archive/v%{version}/desktop-%{version}.tar.gz
# QFileInfo is incomplete unless this translation unit includes it.
Patch0:		nextcloud-qfileinfo.patch

BuildRequires:	cmake(ECM)
BuildRequires:	cmake(KF6Archive)
BuildRequires:	cmake(KF6CoreAddons)
BuildRequires:	cmake(KF6KIO)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Gui)
BuildRequires:	cmake(Qt6Sql)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:	cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:	cmake(Qt6Test)
BuildRequires:	cmake(Qt6QuickTest)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	cmake(Qt6Keychain)
BuildRequires:	cmake(Qt6WebSockets)
BuildRequires:	cmake(Qt6QuickWidgets)
BuildRequires:	cmake(Qt6Core5Compat)
BuildRequires:	cmake(Qt6LinguistTools)
BuildRequires:	cmake(DolphinVcs) > 23.06.0
BuildRequires:	cmake(KDSingleApplication-qt6)
BuildRequires:  doxygen
BuildRequires:  inotify-tools
BuildRequires:  inotifytools-devel
#BuildRequires:  pkgconfig(cloudproviders)
BuildRequires:	pkgconfig(libp11)
BuildRequires:	pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(Qt6Network)
BuildRequires:  pkgconfig(Qt6Concurrent)
# 35.0.0 dropped Qt WebEngine (signup uses the system browser).
BuildRequires:	pkgconfig(xkbcommon-x11)
BuildRequires:	pkgconfig(zlib)
BuildRequires:	python
BuildRequires:	texlive
BuildRequires:	python-sphinx
# State icons are rasterized at configure time. Inkscape exits 127 in the
# cooker build chroot; upstream accepts rsvg-convert with the same -w/-h/-o
# arguments, and quiets the converter's own stderr.
BuildRequires:	librsvg
Requires:	%{libname} = %{EVRD}
Recommends:	%{name}-dolphin = %{EVRD}
BuildSystem:	cmake
BuildOption:	-DCMAKE_SKIP_RPATH:BOOL=OFF
BuildOption:	-DNO_SHIBBOLETH=True
BuildOption:	-DCMAKE_SKIP_INSTALL_RPATH:BOOL=OFF
BuildOption:	-DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON
# OpenSSL 4 dropped ENGINE; stubs make ENGINE_get_default_RSA() return NULL.
BuildOption:	-DCMAKE_CXX_FLAGS="%{optflags} -DOPENSSL_ENGINE_STUBS"
BuildOption:	-DSVG_CONVERTER=/usr/bin/rsvg-convert

%description
Client for the NextCloud cloud storage system

%package dolphin
Summary:	NextCloud integration for the Dolphin file manager
Group:		Graphical desktop/KDE
Requires:	%{name} = %{EVRD}
Enhances:	dolphin

%description dolphin
NextCloud integration for the Dolphin file manager

%package nautilus
Summary:	NextCloud integration for the Nautilus file manager
Group:		Graphical desktop/KDE
Requires:	%{name} = %{EVRD}
Enhances:	nautilus

%description nautilus
NextCloud integration for the Nautilus file manager

%package caja
Summary:	NextCloud integration for the Caja file manager
Group:		Graphical desktop/KDE
Requires:	%{name} = %{EVRD}
Enhances:	caja

%description caja
NextCloud integration for the Caja file manager

%package -n %{libname}
Summary:	Library for NextCloud synchronization
Group:		System/Libraries
%rename %{oldlibname}

%description -n %{libname}
Library for NextCloud synchronization

%package -n %{devname}
Summary:	Development files for NextCloud synchronization
Group:		System/Libraries
Requires:	%{libname} = %{EVRD}

%description -n %{devname}
Development files for NextCloud synchronization

%files -n %{libname}
%{_libdir}/libnextcloudsync.so.*
%{_libdir}/libnextcloud_csync.so.*

%files -n %{devname}
%{_libdir}/libnextcloudsync.so
%{_libdir}/libnextcloud_csync.so
%{_libdir}/nextcloudsync_vfs_suffix.so
%{_libdir}/nextcloudsync_vfs_xattr.so
%{_includedir}/nextcloudsync

%files -f %{name}.lang
%{_datadir}/nemo-python
%{_datadir}/icons/*/*/*/*
%{_datadir}/mime/packages/nextcloud.xml
%{_datadir}/applications/com.nextcloud.desktopclient.nextcloud.desktop
%{_bindir}/nextcloud
%{_bindir}/nextcloudcmd
%{_sysconfdir}/Nextcloud
%{_prefix}/lib/systemd/user/com.nextcloud.desktopclient.nextcloud.service
%dir %{_datadir}/nextcloud
%dir %{_datadir}/nextcloud/i18n

%files dolphin
%{_libdir}/libnextclouddolphinpluginhelper.so
%{_libdir}/qt6/plugins/kf6/kfileitemaction/nextclouddolphinactionplugin.so
%{_libdir}/qt6/plugins/kf6/overlayicon/nextclouddolphinoverlayplugin.so

%files nautilus
%{_datadir}/nautilus-python/extensions/*

%files caja
%{_datadir}/caja-python/extensions/*
