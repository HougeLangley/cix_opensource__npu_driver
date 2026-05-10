%global debug_package %{nil}
%global dkms_name     aipu
%global dkms_ver      %{version}-%{release}

Name:           cix-npu-driver
Version:        1.0.1
Release:        1%{?dist}
Summary:        CIX Orion O6 NPU driver (aipu) with DKMS
License:        GPL-2.0-or-later
URL:            https://github.com/cixtech/cix_opensource__npu_driver
BuildArch:      noarch

Source0:        %{name}-%{version}.tar.gz

Requires:       dkms >= 3.0.0
Requires(post): dkms >= 3.0.0
Requires(preun): dkms >= 3.0.0
Requires:       gcc, make, kernel-devel

%description
This DKMS package provides the CIX NPU kernel module (aipu.ko)
for Orion O6 on Fedora. The module is automatically rebuilt
when the kernel is updated.

%prep
%setup -q -n %{name}-%{version}
sed -i 's/#MODULE_VERSION#/%{dkms_ver}/g' dkms.conf

%build
# DKMS does not build here -- compilation happens on target system at install time

%install
rm -rf %{buildroot}

# Install kernel module source to /usr/src/
SRC_DIR=%{buildroot}/usr/src/%{dkms_name}-%{dkms_ver}
mkdir -p ${SRC_DIR}
cp -a driver/* ${SRC_DIR}/
install -m 644 dkms.conf ${SRC_DIR}/

%post
dkms add -m %{dkms_name} -v %{dkms_ver} || :
dkms build -m %{dkms_name} -v %{dkms_ver} || :
dkms install -m %{dkms_name} -v %{dkms_ver} || :
echo "CIX NPU driver installed. Check: dkms status"

%preun
if [ $1 -eq 0 ]; then
    dkms remove -m %{dkms_name} -v %{dkms_ver} --all || :
fi

%files
/usr/src/%{dkms_name}-%{dkms_ver}/

%changelog
* Sun May 10 2026 houge - 1.0.1-1
- Initial DKMS package for Orion O6 NPU driver (Fedora 44)
