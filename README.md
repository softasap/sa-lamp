# Basic lamp role (archived, splitted into separate roles)

[![Build Status](https://github.com/softasap/sa-lamp/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-lamp/actions?query=workflow%3ACI)

# Update Dec 2018

Actually, this role is combination of `sa-mysql`, `sa-apache`, `sa-apache-php`.
Also, if you are looking into php in fpm mode, that might want to look into `sa-nginx` and `sa-php-fpm`.

> **Update Dec 2026 (boilerplate port)** — this role has been migrated onto
> the current `sa-A-sample` boilerplate (Poetry + molecule libvirt/docker +
> GitHub Actions CI). The stack is now installed from distribution
> repositories on Ubuntu (noble/jammy), Debian (trixie/bookworm), EL 9
> (Rocky) and Alpine 3.19. See the new sections at the end for what changed,
> in particular "MySQL → MariaDB" and "PHP version policy".

# Background

## Challenges to address
  * Optionally install MySQL (you might use external database)
  * Install Lamp

Let's go step by step.

## Describing desired components

Let's list both package dependencies and needed php extensions.
```YAML
  pkg_dependencies:
    - git
    - curl
    - python-dev
    - libmysqlclient-dev

  php_extensions:
    - php5-mysql
    - php5-intl
    - php5-xmlrpc
    - php5-curl
    - php5-gd
```

## Optional MySQL installation

In order to install MySQl, you will need to specify desired mysql root credentials only.
```YAML
  mysql_host: "127.0.0.1"
  mysql_root_user: root
  mysql_root_password: SOMEROOTSECUREPASSWORD
```

## LAMP installation
For LAMP we have ability to install apache either in worker or prefork mode.
This has impact on PHP: it will be installed either as PHP-FPM or via mod_php apache module.
Nowadays worker is preferable.
```YAML
  apache_mode: worker # use prefork or worker variables
  apache2_disable_default: true

  php_family: default # 5.4 | 5.5 | 5.6 | 7.0 | default
```

## Usage example

```YAML

     - {
         role: "sa-lamp",
         option_install_mysql: false
       }


```

### Version History

1.4.0  In OAndrey repo used, the oldest php supported is 5.6 now
1.3.0  (cosmetic) Fixed mess with tags in meta
1.2.0  Support for ansible 2.0 syntax ; Introduced tests for 16.04

(unreleased) Boilerplate port to sa-A-sample (Poetry + libvirt/docker molecule
+ GitHub Actions). No release number assigned — see "Boilerplate port" below.


Usage with ansible galaxy workflow
----------------------------------

If you installed the sa-lamp role using the command


`
   ansible-galaxy install softasap.sa-lamp
`

the role will be available in the folder library/softasap.sa-lamp
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-lamp"
       }

```

## Supported platforms (boilerplate port)

| Family | Releases | MySQL leg | Apache | PHP |
|---|---|---|---|---|
| Ubuntu | noble, jammy | mariadb-server | apache2 | php + mod_php |
| Debian | trixie, bookworm | mariadb-server | apache2 | php + mod_php |
| EL (Rocky) | 9 | mariadb-server | httpd | php-fpm (no mod_php) |
| Alpine | 3.19 | mariadb | apache2 | php8 + mod_php |

## MySQL → MariaDB (boilerplate port)

The legacy role installed `mysql-server`, which on Ubuntu pulled Oracle MySQL
8.0 (and on Debian resolved to MariaDB). The distribution's MySQL-compatible
server on Debian, EL and Alpine today is **MariaDB**, and it is a drop-in on
Ubuntu too. To keep one consistent, distro-tracked behaviour across the whole
matrix the port installs **MariaDB** (the `mariadb-server` / `mariadb`
package) everywhere. The role's `mysql_*` variable names are preserved, so
existing playbooks keep working; only the underlying server changed.

## PHP version policy (boilerplate port)

The legacy `php_family` selector (5.4 / 5.5 / 5.6 / 7.0 / 7.1 / 7.2) has been
removed. Those PHP releases are **end-of-life** and the `ppa:ondrej/php`
repository the old role used no longer serves them. The port always installs
the distribution's PHP (8.x) via `php_family: default`; any other value is
ignored. The `xmlrpc` extension (in the legacy default list) was removed
upstream in PHP 8 and is no longer installed.

## Xdebug (boilerplate port)

The legacy role compiled Xdebug **2.5.5** from source — a release that predates
PHP 8 and cannot load under it. `option_install_xdebug` (default `false`) now
installs the distribution `php-xdebug` package (Xdebug 3.x). The legacy
`xdebug_remote_*` options are mapped to Xdebug 3 syntax on Debian-family hosts.

## Composer

`option_install_composer` (default `true`) installs Composer from the official
installer into `/usr/local/bin/composer`. The legacy per-php-version invoker
scripts are dropped in favour of a single `composer` binary.

## Boilerplate port (what changed under the hood)

* **Tooling**: Poetry environment (`pyproject.toml` / `poetry.lock` /
  `poetry.toml` / `.python-version`), pinned `molecule==25.1.0`,
  `ansible-lint`, `yamllint`, pre-commit hooks.
* **Molecule**: libvirt-backed default scenario (ubuntu2404, debian13, rocky9,
  alpine319) and a docker CI scenario (geerlingguy ubuntu2404/ubuntu2604 with
  the safe cgroup-v2 recipe).
* **CI**: GitHub Actions `ci.yml` (yamllint + ansible-lint; docker molecule)
  and `release.yml` (Galaxy import on tags).
* **Acceptance testing**: `molecule/default/verify.yml` runs a GOLD round-trip
  — it writes a PHP probe into the docroot that connects to MariaDB and reads
  back the server version through Apache, proving the whole LAMP path
  end-to-end.

## Local development

```bash
poetry install
MOLECULE_TEST_ROLE=sa-lamp poetry run molecule test -s default   # libvirt/KVM
MOLECULE_TEST_ROLE=sa-lamp poetry run molecule test -s docker    # CI path
poetry run yamllint .
poetry run ansible-lint
```

See `molecule/default/INSTALL.rst` for the libvirt/vagrant-libvirt
prerequisites.

Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
