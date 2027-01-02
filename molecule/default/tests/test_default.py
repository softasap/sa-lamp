import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_apache_installed(host):
    pkg = host.package('httpd') if _is_redhat(host) else host.package('apache2')

    assert pkg.is_installed


def test_mariadb_installed(host):
    assert host.exists('mariadb')


def test_php_installed(host):
    assert host.run('php -v').rc == 0


def _is_redhat(host):
    return host.system_info.distribution in (
        'redhat', 'rocky', 'almalinux', 'centos')
