# Introduction
This repository is a collection of Python API clients for interacting with the Proemion CANlink mobile 10000 (CLM10k).
It is an open source project. So anyone is encouraged to contribute.

## List of clients
The CLM10k has two local APIs: a protobuf API over websocket and a REST API over HTTPS. This repository has one folder
per API, and each folder holds one Python package per subfolder:

| Folder                                                   | API      | What it is                                                            |
|----------------------------------------------------------|----------|-----------------------------------------------------------------------|
| [protobuf/clmprotowrapper](protobuf/clmprotowrapper)     | Protobuf | Python bindings generated from `clmapi.proto`                         |
| [protobuf/clmprotoclient](protobuf/clmprotoclient)       | Protobuf | Websocket client on top of `clmprotowrapper`, plus the `clmshell` CLI |
| [rest/clmrestclient](rest/clmrestclient)                 | REST     | Synchronous client (urllib3)                                          |
| [rest/clmrestclient_async](rest/clmrestclient_async)     | REST     | Asynchronous client (httpx)                                           |

The protobuf packages are on PyPI. See the README in their folders.
For the REST clients (install, usage, generate and release), see [rest/README.md](rest/README.md).

## Contribution Guidelines
- The main branch is protected to ensure stability. Direct pushes are not allowed.
- Contributions must be made via Pull Requests (PRs).
- PRs will be reviewed before merging to ensure quality and consistency.
