```console
$ kubectl get user waischbrot -o yaml
```

```yaml
apiVersion: humans/v1
kind: Developer
metadata:
  name: lukas
  handle: waischbrot
  pronouns: he/him
  region: de
  age: 21
  annotations:
    note: >-
      Not really a coder, more someone who solves problems with software.
      At work, for customers, at uni or on my own servers: different problem,
      same job. Pick it up, figure it out, ship it.
spec:
  role: Software Developer @ dmTECH
  education: Computer Science student
  focus:
    - distributed systems
    - software architecture
    - context engineering (AI apps, e.g. risk analysis)
    - minecraft servers & game design
  servers: [plunzi.net, moonvale.eu]
  stack:
    languages: [rust, kotlin, java, python]
    frameworks: [spring, gradle]
    data: [postgres, mongodb, mysql, redis, elasticsearch]
    messaging: [kafka, rabbitmq]
    infra: [docker, kubernetes]
  cluster:
    distribution: k3s
    provider: hetzner
status:
  phase: Building
  commits: 1606
  pullRequests: 15
  onGitHubSince: 2021
  lastSync: 2026-12-26
```

```console
$ kubectl logs waischbrot --tail=3
```

```text
2026-12-26  idle     nothing public lately, probably cooking
```

### Reach me

[![Mail](https://img.shields.io/badge/mail-lukas.bollhoefer%40gmx.de-222?style=for-the-badge&logo=maildotru&logoColor=white)](mailto:lukas.bollhoefer@gmx.de)
