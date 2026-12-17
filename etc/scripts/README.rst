This directory contains the tools to manage a directory of thirdparty Python
package source, wheels and metadata pin, build, update, document and publish to
a PyPI-like repo (GitHub release).

NOTE: These are tested to run ONLY on Linux.


Thirdparty packages management scripts
======================================

Pre-requisites
--------------

* The tools here can run either in their own isolated virtualenv or in the
  main configured development virtualenv. These requirements need to be
  installed::

      pip install --requirement etc/scripts/requirements.txt

TODO: we need to pin the versions of these tools



Populate a thirdparty directory with wheels, sources, .ABOUT and license files
------------------------------------------------------------------------------

Scripts
~~~~~~~

* **fetch_thirdparty.py** will fetch package wheels, source sdist tarballs
  and their ABOUT, LICENSE and NOTICE files to populate a local directory from
  a list of PyPI simple URLs (typically PyPI.org proper and our self-hosted PyPI)
  using pip requirements file(s), specifiers or pre-existing packages files.
  Fetch wheels for specific python version and operating system combinations.

* **check_thirdparty.py** will check a thirdparty directory for errors.


Upgrade virtualenv app
----------------------

The bundled virtualenv.pyz has to be upgraded by hand and is stored under
etc/thirdparty

* Fetch https://github.com/pypa/get-virtualenv/raw/<latest tag>/public/virtualenv.pyz
  for instance https://github.com/pypa/get-virtualenv/raw/20.2.2/public/virtualenv.pyz
  and save to thirdparty and update the ABOUT and LICENSE files as needed.

* This virtualenv app contains also bundled pip, wheel and setuptools that are
  essential for the installation to work.


Other files
===========

The other files and scripts are test, support and utility modules used by the
main scripts documented here.
