# Security Policy

## Known Vulnerabilities

### Apache Airflow 2.10.4 - Proxy Credentials Exposure

**Status**: Known Issue  
**Severity**: Medium  
**CVE**: Related to proxy credential leakage in task logs  
**Affected Versions**: All versions < 3.1.6 (including 2.10.4)  
**Patched Version**: 3.1.6

#### Description
Apache Airflow versions below 3.1.6 may leak proxy credentials for various providers in task logs. This affects our current version (2.10.4).

#### Impact
If you use HTTP/HTTPS proxy configurations with authentication in your Airflow environment, credentials may be exposed in task execution logs.

#### Mitigation Strategies

**For Current Setup (2.10.4):**

1. **Avoid Proxy Credentials in Logs**
   - Do not use proxy authentication if possible
   - Use network-level security instead of proxy auth
   - Configure firewall rules to restrict access

2. **Restrict Log Access**
   - Limit access to Airflow logs to authorized personnel only
   - Use Airflow's RBAC to control who can view task logs
   - Regularly rotate any proxy credentials used

3. **Use Airflow Connections Securely**
   - Store credentials in Airflow Connections, not in DAG code
   - Use secrets backend (AWS Secrets Manager, HashiCorp Vault, etc.)
   - Enable connection masking in Airflow configuration

4. **Environment Configuration**
   ```python
   # In airflow.cfg or environment variables
   [core]
   hide_sensitive_var_conn_fields = True
   sensitive_var_conn_names = PROXY_USER,PROXY_PASSWORD,HTTP_PROXY,HTTPS_PROXY
   ```

5. **Monitor and Audit**
   - Regularly review task logs for exposed credentials
   - Set up alerts for suspicious access patterns
   - Audit log access regularly

#### Upgrading to Airflow 3.x

If you need the security patch, you can upgrade to Apache Airflow 3.1.6 or later:

**⚠️ Warning**: Airflow 3.x has breaking changes. Review the [migration guide](https://airflow.apache.org/docs/apache-airflow/stable/migration-guide.html) before upgrading.

**To upgrade:**

1. Update `requirements.txt`:
   ```
   apache-airflow==3.1.6
   ```

2. Update `docker-compose.yml`:
   ```yaml
   image: apache/airflow:3.1.6
   ```

3. Review and update DAGs for compatibility
4. Test thoroughly in a development environment first

#### Why We Use 2.10.4

- **Stability**: Version 2.10.4 is the latest stable release in the 2.x series
- **Compatibility**: Better ecosystem compatibility with existing providers
- **Test Environment**: This is a test/learning repository
- **Mitigation**: The vulnerability is mitigatable with proper configuration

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
