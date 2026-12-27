# TrendRadarD 可选配置

同步时没有发现 IDHK 独有的业务代码或配置。`compact.env` 是新增的演示配置，启用后每个关键词最多显示 5 条新闻，仅影响展示。这个数值不代表历史偏好。

在仓库根目录使用 uv 和 Python 3.12 或更高版本。以下命令只读取配置和调度状态，不运行采集或推送。

```sh
uv run --frozen --env-file plugins/idhk/compact.env python -m trendradar --show-schedule
uv run --frozen --with pytest python -m pytest -q plugins/idhk
```

正常运行时按需选择一条命令。运行可能触发上游配置中的采集和通知。

```sh
# 本次启用
uv run --frozen --env-file plugins/idhk/compact.env python -m trendradar
# 本次停用，沿用上游配置
uv run --frozen python -m trendradar
```

配置只在指定文件的进程中生效。已有同名进程环境变量优先，其次是指定文件、仓库根目录的 `.env` 和上游 YAML。停用不会清除你自行设置的环境变量。

后续定制可在此目录添加只含非敏感参数的环境文件，用 `--env-file` 选择。可用字段以 `trendradar/core/loader.py` 实际支持的环境变量为准。私有配置请放在仓库外。整个目录可以独立复制或移除，上游 Python 入口、Docker 和 GitHub Actions 都不会自动加载它。
