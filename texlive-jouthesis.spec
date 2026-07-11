%global tl_name jouthesis
%global tl_revision 78319

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Template for Jiangsu Ocean University undergraduate thesis
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/jouthesis
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/jouthesis.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/jouthesis.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a standards-first LaTeX template for Jiangsu Ocean University
undergraduate theses. It provides a thesis class, handbook form
templates, academic heading rules, reproducible font routing for
KaiTi_GB2312/SimSun/SimHei/Times New Roman, bundled open-source fallback
fonts, and end-to-end regression checks for handbook alignment and
cross-platform builds.

