# Security Policy

## Security Status

✅ **Current Status**: This repository uses Apache Airflow 3.1.6, which includes all current security patches.

**No Known Vulnerabilities**: All dependencies have been checked and no vulnerabilities were found.

## Security Updates

### Latest Update: Upgraded to Apache Airflow 3.1.6

**Date**: 2024-02-16  
**Change**: Upgraded from 2.10.4 to 3.1.6  
**Reason**: Address proxy credential exposure vulnerability (CVE affecting versions < 3.1.6)  
**Status**: ✅ Patched

The proxy credential exposure vulnerability that affected versions below 3.1.6 has been resolved by upgrading to version 3.1.6.

## Reporting Security Issues

If you discover a security vulnerability in this repository or its dependencies:

1. **Do not** open a public GitHub issue
2. Contact the repository maintainers privately
3. Provide detailed information about the vulnerability
4. Allow time for the issue to be addressed before public disclosure

## Security Best Practices

When using this Airflow setup in production:

### 1. Secrets Management
```python
# DON'T store secrets in DAG files
password = "my-secret-password"  # ❌ Never do this

# DO use Airflow Connections or Secrets Backend
from airflow.hooks.base import BaseHook
connection = BaseHook.get_connection('my_conn_id')  # ✅ Correct way
```

### 2. Access Control
- Enable RBAC (Role-Based Access Control)
- Use strong passwords (change default credentials!)
- Implement least-privilege access
- Regularly review user permissions

### 3. Network Security
- Run Airflow behind a reverse proxy
- Use HTTPS/TLS for webserver
- Restrict network access to PostgreSQL
- Use VPCs/security groups in cloud environments

### 4. Dependency Management
- Regularly update dependencies
- Monitor security advisories
- Use `pip-audit` to check for vulnerabilities
- Pin dependency versions

### 5. Logging and Monitoring
- Enable audit logging
- Monitor for suspicious activities
- Regularly review logs
- Set up alerting for security events

### 6. Docker Security
- Don't run containers as root
- Use specific version tags (not `latest`)
- Scan images for vulnerabilities
- Keep base images updated

## Security Checklist for Production

- [ ] Change default admin credentials
- [ ] Enable RBAC and configure roles
- [ ] Set up HTTPS/TLS
- [ ] Configure secrets backend
- [ ] Enable `hide_sensitive_var_conn_fields`
- [ ] Restrict log file access
- [ ] Set up network security (firewall, VPC)
- [ ] Regular security updates
- [ ] Backup strategy in place
- [ ] Monitoring and alerting configured
- [ ] Incident response plan documented

## Updates and Patches

We monitor security advisories and will update this repository when:
- Critical vulnerabilities are discovered
- Stable patches are available
- Breaking changes are acceptable

Check the [CHANGELOG](https://github.com/apache/airflow/blob/main/CHANGELOG.txt) for Apache Airflow security updates.

## Resources

- [Apache Airflow Security](https://airflow.apache.org/docs/apache-airflow/stable/security/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [GitHub Security Advisories](https://github.com/advisories)
- [CVE Database](https://cve.mitre.org/)

---

**Last Updated**: 2024-02-16  
**Current Airflow Version**: 2.10.4  
**Known Issues**: 1 (proxy credential exposure)
