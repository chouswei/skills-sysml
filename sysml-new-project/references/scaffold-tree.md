# Scaffold tree (house default)

Used by the Scaffold mode of [sysml-new-project](../SKILL.md), step 1.

```
sysml-models/
├── config.yaml
├── README.md
├── models/
│   ├── connections-<slug>.sysml   # if needed
│   ├── requirements-<slug>.sysml
│   ├── deploy-<slug>.sysml
│   ├── behaviour-<slug>.sysml     # optional
│   └── root-<slug>.sysml          # always last in config
├── outputs/
│   └── README.md
└── proposals/                     # agent proposals; not SSOT until human Save
    └── README.md
```
