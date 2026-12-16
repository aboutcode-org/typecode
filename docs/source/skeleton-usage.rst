Usage
=====
A brand new project
-------------------
.. code-block:: bash

    git init my-new-repo
    cd my-new-repo
    git pull git@github.com:nexB/skeleton

    # Create the new repo on GitHub, then update your remote
    git remote set-url origin git@github.com:nexB/your-new-repo.git

From here, you can make the appropriate changes to the files for your specific project.

Update an existing project
---------------------------
.. code-block:: bash

    cd my-existing-project
    git remote add skeleton git@github.com:nexB/skeleton
    git fetch skeleton
    git merge skeleton/main --allow-unrelated-histories

This is also the workflow to use when updating the skeleton files in any given repository.

Customizing
-----------

You typically want to perform these customizations:

- remove or update the src/README.rst and tests/README.rst files
- set project info and dependencies in setup.cfg
- check the configure and configure.bat defaults

Configuring the project
-----------------------

You can configure the project as needed, typically when you update dependencies
or use a new checkout.

If the virtual env for the project becomes polluted, or you would like to remove
it, use the ``--clean`` option:

.. code-block:: bash

    ./configure --clean

Then you can run ``./configure`` again to set up the project virtual environment.

To set up the project for development use:

.. code-block:: bash

    ./configure --dev

To update the project dependencies (adding, removing, updating packages, etc.),
update the dependencies in ``setup.cfg``, then run:

.. code-block:: bash

    ./configure --clean
    ./configure --dev
