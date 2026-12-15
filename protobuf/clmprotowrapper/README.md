# About
Wrapper for the protocol buffer API of the CANlink mobile 10000

# Installation

The latest built version can be installed from PyPI.
Install from PyPI using `pip`:

```
pip install clmprotowrapper
```

# Building
We use [poetry](https://python-poetry.org) as build system.

`clmprotowrapper/clmapi_pb2.py` is generated from `clmapi.proto` by `build.py` and is committed to the repository.
So after you change `clmapi.proto`, regenerate it first:

```
pip install -r requirements-build.txt
python build.py
```

Then build the package with `poetry build`. CI fails if the committed `clmapi_pb2.py` does not match `clmapi.proto`.

### Build a version for a new version of the device API
For this use-case you can replace the `clmapi.proto` with a new version, regenerate `clmapi_pb2.py` and then run a new
build. The latest version of `clmapi.proto` can be downloaded under https://www.proemion.com/download-center -> Devices.
The first three numbers of this package version match the firmware version (which is also the version of the protobuf
API), for example `3.4.0`. A post-release number, for example `3.4.0.post1`, is only for packaging fixes with the same
`clmapi.proto`.

### Building custom versions
In case you need a custom version, e.g. because you might have a different proto API version running on your
device, you can replace the `clmapi.proto` with your custom version, regenerate `clmapi_pb2.py` and then run a new
build with `poetry build`.