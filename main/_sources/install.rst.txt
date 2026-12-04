.. _installation:

How to install **yadg**
=======================
**yadg** is available on the `Python Package Index <https://pypi.org/project/yadg/>`_, which means the latest stable version can be installed using ``pip``:

.. code-block:: bash

    pip install yadg

To install the latest development version of **yadg**, which is available on `the project GitHub <https://github.org/dgbowl/yadg>`_, you can use the ``git+https://`` installation path:

.. code-block:: bash

    pip install git+https://github.org/dgbowl/yadg.git

Finally, **yadg** supports editable installations. If you want to access the test suite, the easiest way to install **yadg** would be to clone the GitHub repository, install **yadg** in editable mode with ``[testing]`` optional dependencies, and run the test suite via ``pytest``:

.. code-block:: bash

    git clone https://github.org/dgbowl/yadg.git
    cd yadg
    pip install -e .[testing]
    pytest -vvx


.. note::
    As of ``yadg-7.1``, symbolic links are used to de-duplicate data files in the test suite. To get the tests working on Windows, you may have to:

      - make sure that ``git config core.symlinks`` returns ``true``,
      - make sure your user has ``mklink`` permissions (e.g. via enabling "Developer mode")

    See `this Stack Overflow thread <https://stackoverflow.com/questions/5917249/git-symbolic-links-in-windows/59761201#59761201>`_ for further info.
