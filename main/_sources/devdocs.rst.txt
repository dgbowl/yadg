Developer documentation
-----------------------
.. important::

   No LLM / No generative AI policy.

   - Please do not generate issues using LLMs.
   - Do not create patches or submit pull requests with LLM-generated code.
   - Please do not post LLM-generated comments on the issue tracker.

   For further reasoning, please refer to `Johannes Link's excellent blog on this issue <https://blog.johanneslink.net/2025/11/04/to-gen-or-not-to-gen/>`_.

.. note::

    If you want to use yadg in your project, you probably want to see :ref:`the API of the extractor mode <extractor api>` or process a `dataschema` using :func:`yadg.core.process_schema`.

The project follows fairly standard developer practices. Every new feature should be associated with a test, and every PR requires linting and formatting using ``ruff``.


Testing
```````
Tests are located in the ``tests`` folder of the repository, and are executed using ``pytest`` for every commit in every PR. On Windows, make sure your git installation supports symbolic links, and your user is allowed to create them -- see `this Stack Overflow thread <https://stackoverflow.com/questions/5917249/git-symbolic-links-in-windows/59761201#59761201>`_ for further info.

If a new test requires additional data (input files, schemas, etc.), they can be placed in a folder using the name of the test module (that is, ``test_yadg.py`` has its test files in ``test_yadg`` folder). Tests for new extractors should be added into separate test modules, using ``test_x_{extractor_name}`` nomenclature.

If you wish to reuse such additional files between different test modules, avoid copying them. Please move that file into the ``tests/common`` directory instead, and use symbolic links to make it available in the individual test modules.

A convenient testing function :func:`compare_datatrees` is available in the :mod:`tests.utils` module. This function is useful for comparing two :class:`~xarray.DataTree` object, optionally including metadata.

Formatting
``````````
All files should be formatted by ``ruff format``. Lines containing text fields, including docstrings, should be between 80-88 characters in length. Imports of functions should be absolute, that is including the ``yadg.`` prefix.


Implementing new features
``````````````````````````
**New extractors** should be implemented by:

- adding their schema into :class:`dgbowl_schemas.yadg.dataschema.DataSchema`
- adding their implementation in a separate Python package under :mod:`yadg.extractors`

Each extractor should be documented by adding a structured docstring at the top of the file. This documentation should describe the application and usage of the extractor, and refer to the Pydantic audotocs via :obj:`~dgbowl_schemas.yadg.dataschema` to discuss the features exposed via the parameters dictionary. If the filetype extracted is binary, a description of the file structure should be provided in the docstring. Every new filetype will have to be added into the :mod:`~dgbowl_schemas.yadg.dataschema.filetype` module as well.
