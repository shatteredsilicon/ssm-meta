%define debug_package   %{nil}

Name:           ssm-meta
Summary:        SSM meta-package
Version:        %{_version}
Release:        %{_release}
License:        Apache-2.0

Requires: MariaDB-server = 10.4.34.1
Requires: MariaDB-client = 10.4.34.1
Requires: prometheus = 3.13.7
Requires: ssm-qan-api = 9.5.0
Requires: percona-toolkit = 3.7.0
Requires: ssm-dashboards = 9.5.0
Requires: ssm-server = 9.5.0
Requires: ssm-client = 9.5.0
Requires: ssm-manage = 9.5.0
Requires: ssm-managed = 9.5.0
Requires: rds_exporter = 9.5.0
Requires: snmp_exporter = 9.5.0.31.0.0

%description
SSM meta-package

%files
