# BART 静态网站版本

这个项目已整理为可直接托管的静态网站（例如 GitHub Pages、Netlify、Vercel 静态模式）。

## 目录说明

- `index.html`：网页入口
- `BART.js`：现代浏览器实验脚本（ES Module）
- `BART-legacy-browsers.js`：旧浏览器兼容脚本（nomodule）
- `*.png`、`condition.xlsx`：实验资源文件
- `data/`：运行时数据输出目录占位（仓库中仅保留 `.gitkeep`）

## 已做的静态化处理

- PsychoJS 运行库改为直接从 `https://pavlovia.org/lib/` 加载（不依赖本地 `lib/` 目录）
- 运行生成的数据文件默认不再纳入版本控制（`data/` 已忽略）
- 本地敏感目录 `.ssh/` 已加入忽略规则

## 本地预览

建议用任意静态服务器启动（不要直接双击 `index.html`）：

```bash
python -m http.server 8000
```

然后打开：

`http://localhost:8000/`

## 部署到 GitHub Pages

1. 推送到 GitHub 仓库（你已完成）
2. 在仓库设置中开启 Pages（`Deploy from a branch`）
3. 选择 `master` 分支根目录 `/ (root)`
4. 等待部署完成后访问站点 URL

## 注意

- 该实验使用 PsychoJS 在线库，部署环境需要能访问 `pavlovia.org`
- 浏览器端文件写入受限，数据保存行为取决于运行平台与配置