# 王童曦的个人主页

## 更新内容

- **侧栏资料、个人简介与近期动态**　在 `content/zh.md` 或 `content/en.md` 修改相应语言的文字。更换头像时替换 `content/portrait.jpg`，联系方式统一在 `content/contact.md` 修改。
- **教学、荣誉与教育经历**　在 `content/background.zh.md` 或 `content/background.en.md` 的对应标题下添加内容，每条记录以 `- ` 开头。
- **论文**　两个首页展示 `content/papers.md` 中的已录用论文。预印本保存在 `content/preprints.md`。录用后，将对应条目移入 `papers.md`，并将第一行改为发表会议或期刊及年份。
- **项目**　在 `content/projects.zh.md` 和 `content/projects.en.md` 编辑列表。
- **文章**　在 `content/articles/` 新建 Markdown 文件，例如 `reading-note.md`，按下面的格式填写。语言可填 `zh` 或 `en`。文章会按日期排列，文件名决定文章网址。在 `build.py` 中将 `SHOW_HOME_WRITING` 设为 `True` 后重新构建，即可恢复首页文章栏目和导航入口。

```markdown
---
title: 阅读笔记
date: 2026-12-02
lang: zh
---

在这里写正文。
```

## 本地预览

在仓库目录执行以下命令，然后打开 `http://localhost:8000/`。修改 Markdown 后再次运行 `python build.py` 并刷新页面。

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory _site --bind 127.0.0.1
```

提交到 `main` 后，GitHub Actions 会构建并发布网站。
