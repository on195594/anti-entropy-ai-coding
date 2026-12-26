# 任务队列改造方案

目标：任务失败后能看到原因并重跑。现在失败只写日志，上月有 6 个任务失败后没人发现。

1. 新建 `job_runs` 表：`job_id`、`kind`、`args_json`、`status`、`error`、`started_at`、`finished_at`。
2. 从 `jobs` 表删除 `payload` 列，参数以后只存在 `job_runs.args_json`。
3. `worker.py` 每次执行写一条 `job_runs`；失败写 `status=failed` 和异常文本。
4. 回填历史：遍历 `jobs`，把 `payload` 解析成 `args_json`，写入 `job_runs`，状态记为 `imported`。
5. 任务领取加租约：`lease_owner`、`lease_expires_at`，worker 每 10 秒续约心跳，过期后由其他 worker 接管。
6. 命令行加 `jobs retry <id>`，按 `args_json` 重新入队。

存储沿用 SQLite，停机后一次性切换，不做双写。
