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
  contact: lukas.bollhoefer@gmx.de
  age: {{AGE}}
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
  minecraft: [plunzi.net, moonvale.eu]
  stack:
    core: [rust, kotlin, java, spring]
    scripting: [python]
    data: [postgres, mongodb, redis, kafka, rabbitmq]
    runtime: [docker, kubernetes]
  homelab: self-managed k3s cluster on hetzner
status:
  phase: Building
  onGitHubSince: {{SINCE}}
  lastSync: {{DATE}}
```

```console
$ kubectl logs waischbrot --tail=3
```

```text
{{LOGS}}
```
