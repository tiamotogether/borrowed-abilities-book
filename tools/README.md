# 阅读文件的生成与检查

正文源文件为 `原稿/全书完整版.md`，分章内容与原稿保持一致。

使用 Node.js 20.19 或更新版本、Python 3、Chromium。安装工具依赖后执行：

```sh
npm ci --prefix tools
node tools/build-book.cjs
python3 tools/render_pdf.py
python3 tools/package_release.py
```

PDF步骤还需要 Python 的 Playwright 和 PyMuPDF 包，可在单独的虚拟环境中安装。脚本使用系统中的 `chromium`，不自动下载浏览器。

网页自带样式和搜索逻辑，无需网络资源即可阅读。构建脚本只处理本地原稿，不获取外部书籍或执行书稿中的内容。

发布前检查桌面和手机阅读、搜索有结果和无结果、目录及翻页、打印表格和正文完整性。版本更新时同步 `build-book.cjs` 的版本信息和项目更新记录。PDF输出名由book.json读取。版式参数在book-layout.css；render_pdf.py会两次排版计算目录页码并加入页眉页脚。

PDF保留分章换页和可点击目录。跨页表格重复表头属于排版行为，正文仍以原稿为准。
