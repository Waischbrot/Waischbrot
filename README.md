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
  region: de            # Germany
  age: 21
spec:
  role: Software Developer @ dmTECH
  education: Computer Science student
  languages:
    daily: [rust, kotlin]
    fluent: [java]      # years of it, written by hand
    tooling: [python]   # glue for whatever needs gluing
  infra:
    containers: docker
    orchestration: kubernetes
    homelab: self-managed k8s cluster on hetzner
  offDuty: [long-distance running, reading]
status:
  phase: Building
  publicRepos: 10
  followers: 13
  lastSync: 2026-12-26
```

```console
$ kubectl logs waischbrot --tail=3
```

```text
2026-12-26  idle     nothing public lately, probably cooking
```

<sub>Reach me: <a href="mailto:lukas.bollhoefer@gmx.de">lukas.bollhoefer@gmx.de</a> · this page regenerates itself daily</sub>
