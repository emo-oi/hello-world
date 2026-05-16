# 个人简历网页

这是一个使用 Python 标准库实现的简单个人简历网页，不依赖 Flask 或 Django，适合直接在 `conda base` 环境中运行。

## 运行方式

```powershell
conda activate base
python app.py
```

启动后，在浏览器打开：

```text
http://127.0.0.1:8000
```

## 修改内容

简历内容都在 [app.py](/E:/code/app.py:10) 的 `RESUME` 变量里，包括：

- 姓名
- 标题
- 简介
- 联系方式
- 技能
- 工作经历
- 项目经历
- 教育经历

## 说明

- 页面是响应式的，手机和桌面都可以正常查看。
- 如果你想换成你的真实信息，直接改 `RESUME` 里的占位内容即可。
