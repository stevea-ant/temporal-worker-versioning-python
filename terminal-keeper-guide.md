# Terminal Keeper Demo Flow

## Layout

| Tab | Split Panes |
|-----|-------------|
| 1 | `worker-v1` \| `worker-v2` |
| 2 | `promote-v1` \| `promote-v2` |
| 3 | `starter-v1` \| `starter-v2` |
| 4 | `describe` \| `list-v1` \| `list-v2` |

## Steps

| Step | Terminal | Action |
|------|----------|--------|
| 1 | `worker-v1` | Hit Enter to start v1 |
| 2 | `promote-v1` | Hit Enter (promotes v1) |
| 3 | `starter-v1` | Hit Enter (workflow → v1) |
| 4 | Watch `worker-v1` pane for cyan output |
| 6 | `worker-v2` | Hit Enter to start v2 |
| 7 | `promote-v2` | Hit Enter (promotes v2) |
| 9 | `starter-v2` | Hit Enter (workflow → v2) |
| 10 | `describe` | Hit Enter (deployment status) |
| 11 | `list-v1` / `list-v2` | Hit Enter (query workflows by version) |
