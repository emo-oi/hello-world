from __future__ import annotations

from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Iterable


HOST = "127.0.0.1"
PORT = 8000


RESUME = {
    "name": "牟一",
    "title": "西北工业大学 · 材料学学生",
    "tagline": "关注材料设计、工程实践与扎实的理工科训练。",
    "location": "西北工业大学",
    "email": "you@example.com",
    "phone": "+86 138-0000-0000",
    "website": "https://your-portfolio.example.com",
    "summary": (
        "我叫牟一，来自西北工业大学，专业方向为材料学。"
        " 我关注材料基础理论、工程应用与科研训练，也希望持续提升自己的"
        " 分析能力、实践能力与跨学科视野。"
    ),
    "skills": [
        "材料学基础",
        "材料性能分析",
        "实验数据整理",
        "文献阅读",
        "Python",
        "Office / 报告撰写",
    ],
    "experience": [
        {
            "company": "某科技公司",
            "role": "Python 开发工程师",
            "period": "2023 - 至今",
            "details": [
                "负责内部自动化平台开发，减少重复人工操作时间。",
                "设计数据处理脚本与报表流程，提高业务分析效率。",
                "维护线上服务稳定性，定位并修复生产环境问题。",
            ],
        },
        {
            "company": "某互联网团队",
            "role": "实习开发",
            "period": "2022 - 2023",
            "details": [
                "参与后台接口开发与联调，支持前端页面交付。",
                "编写测试脚本与部署文档，提升交接效率。",
            ],
        },
    ],
    "projects": [
        {
            "name": "自动化数据日报系统",
            "description": "使用 Python 定时抓取、清洗并生成日报，支持邮件分发。",
        },
        {
            "name": "个人作品展示站",
            "description": "搭建简洁响应式页面，集中展示项目、技能与联系方式。",
        },
    ],
    "education": {
        "school": "西北工业大学",
        "major": "材料学",
        "period": "在读",
    },
}


def render_list(items: Iterable[str]) -> str:
    return "".join(f"<li>{escape(item)}</li>" for item in items)


def render_experience(items: Iterable[dict]) -> str:
    blocks = []
    for item in items:
        details = render_list(item["details"])
        blocks.append(
            f"""
            <article class="card timeline-item">
              <div class="timeline-head">
                <div>
                  <h3>{escape(item["role"])}</h3>
                  <p class="muted strong">{escape(item["company"])}</p>
                </div>
                <span class="pill">{escape(item["period"])}</span>
              </div>
              <ul class="detail-list">{details}</ul>
            </article>
            """
        )
    return "".join(blocks)


def render_projects(items: Iterable[dict]) -> str:
    blocks = []
    for item in items:
        blocks.append(
            f"""
            <article class="card project-card">
              <h3>{escape(item["name"])}</h3>
              <p>{escape(item["description"])}</p>
            </article>
            """
        )
    return "".join(blocks)


def build_html() -> str:
    skill_tags = "".join(f"<span class='skill-tag'>{escape(skill)}</span>" for skill in RESUME["skills"])
    experience_html = render_experience(RESUME["experience"])
    projects_html = render_projects(RESUME["projects"])
    education = RESUME["education"]

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(RESUME["name"])} | 个人简历</title>
  <style>
    :root {{
      --bg: #081b35;
      --bg-soft: #10284d;
      --paper: rgba(244, 248, 255, 0.9);
      --ink: #10213d;
      --muted: #47607f;
      --accent: #0d4d94;
      --accent-deep: #08366d;
      --line: rgba(16, 33, 61, 0.12);
      --shadow: 0 24px 60px rgba(3, 18, 41, 0.22);
      --radius: 24px;
    }}

    * {{
      box-sizing: border-box;
    }}

    html {{
      scroll-behavior: smooth;
    }}

    body {{
      margin: 0;
      min-height: 100vh;
      font-family: "Aptos", "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
      color: var(--ink);
      background:
        radial-gradient(circle at 12% 10%, rgba(126, 186, 255, 0.2), transparent 24%),
        radial-gradient(circle at 88% 18%, rgba(33, 118, 210, 0.28), transparent 22%),
        linear-gradient(145deg, #07162c 0%, #0a2142 48%, #11315d 100%);
    }}

    body::before {{
      content: "";
      position: fixed;
      inset: 0;
      pointer-events: none;
      background-image:
        linear-gradient(rgba(153, 194, 255, 0.1) 1px, transparent 1px),
        linear-gradient(90deg, rgba(153, 194, 255, 0.08) 1px, transparent 1px);
      background-size: 34px 34px;
      mask-image: linear-gradient(to bottom, rgba(0,0,0,0.92), transparent 88%);
    }}

    body::after {{
      content: "NPU";
      position: fixed;
      right: 26px;
      bottom: 10px;
      font-size: clamp(72px, 13vw, 140px);
      font-weight: 800;
      letter-spacing: 0.1em;
      color: rgba(203, 224, 255, 0.08);
      pointer-events: none;
      transform: rotate(-90deg);
    }}

    .container {{
      width: min(1080px, calc(100% - 32px));
      margin: 0 auto;
      padding: 48px 0 64px;
    }}

    .hero {{
      position: relative;
      overflow: hidden;
      border: 1px solid rgba(255,255,255,0.45);
      border-radius: calc(var(--radius) + 8px);
      padding: 40px;
      background: linear-gradient(145deg, rgba(243, 248, 255, 0.96), rgba(225, 236, 252, 0.84));
      box-shadow: var(--shadow);
      animation: rise 0.8s ease-out both;
    }}

    .hero::after {{
      content: "";
      position: absolute;
      right: -40px;
      top: -40px;
      width: 220px;
      height: 220px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(13, 77, 148, 0.26), rgba(13, 77, 148, 0));
    }}

    .eyebrow {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-size: 13px;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--accent-deep);
    }}

    .eyebrow::before {{
      content: "";
      width: 38px;
      height: 1px;
      background: currentColor;
    }}

    h1, h2, h3, p {{
      margin: 0;
    }}

    h1 {{
      margin-top: 16px;
      font-size: clamp(36px, 7vw, 68px);
      line-height: 0.98;
      letter-spacing: -0.04em;
    }}

    .hero-grid {{
      position: relative;
      z-index: 1;
      display: grid;
      grid-template-columns: 1.5fr 0.9fr;
      gap: 28px;
      align-items: end;
    }}

    .hero-copy {{
      display: grid;
      gap: 18px;
    }}

    .hero-copy .title {{
      font-size: clamp(18px, 2.8vw, 28px);
      color: var(--muted);
    }}

    .hero-copy .tagline {{
      font-size: 18px;
      line-height: 1.7;
      max-width: 60ch;
    }}

    .hero-card {{
      border-radius: 22px;
      padding: 22px;
      background: rgba(255, 255, 255, 0.7);
      border: 1px solid rgba(255,255,255,0.65);
      backdrop-filter: blur(8px);
    }}

    .contact-list {{
      display: grid;
      gap: 12px;
      font-size: 15px;
    }}

    .contact-list span {{
      color: var(--muted);
      display: block;
      margin-bottom: 4px;
      font-size: 13px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
    }}

    .contact-list a {{
      color: var(--ink);
      text-decoration: none;
      word-break: break-all;
    }}

    .layout {{
      display: grid;
      grid-template-columns: 0.92fr 1.28fr;
      gap: 24px;
      margin-top: 24px;
    }}

    .stack {{
      display: grid;
      gap: 24px;
    }}

    .card {{
      padding: 28px;
      border-radius: var(--radius);
      background: var(--paper);
      border: 1px solid rgba(255,255,255,0.65);
      box-shadow: var(--shadow);
      backdrop-filter: blur(8px);
      animation: rise 0.8s ease-out both;
    }}

    .stack .card:nth-child(1) {{ animation-delay: 0.08s; }}
    .stack .card:nth-child(2) {{ animation-delay: 0.16s; }}
    .stack .card:nth-child(3) {{ animation-delay: 0.24s; }}
    .main .card:nth-child(1) {{ animation-delay: 0.1s; }}
    .main .card:nth-child(2) {{ animation-delay: 0.18s; }}
    .main .card:nth-child(3) {{ animation-delay: 0.26s; }}

    .section-title {{
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 18px;
      font-size: 20px;
    }}

    .section-title::after {{
      content: "";
      flex: 1;
      height: 1px;
      background: var(--line);
    }}

    .muted {{
      color: var(--muted);
    }}

    .strong {{
      font-weight: 600;
    }}

    .summary {{
      line-height: 1.8;
      font-size: 16px;
    }}

    .skills {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }}

    .skill-tag, .pill {{
      display: inline-flex;
      align-items: center;
      padding: 8px 12px;
      border-radius: 999px;
      background: rgba(13, 77, 148, 0.1);
      color: var(--accent-deep);
      font-size: 14px;
    }}

    .timeline-item + .timeline-item,
    .project-card + .project-card {{
      margin-top: 16px;
    }}

    .timeline-head {{
      display: flex;
      justify-content: space-between;
      gap: 16px;
      align-items: flex-start;
      margin-bottom: 14px;
    }}

    .detail-list {{
      margin: 0;
      padding-left: 18px;
      line-height: 1.8;
      color: var(--muted);
    }}

    .project-card h3 {{
      margin-bottom: 10px;
    }}

    .project-card p {{
      line-height: 1.75;
      color: var(--muted);
    }}

    .education-line {{
      display: grid;
      gap: 8px;
      line-height: 1.7;
    }}

    .footer-note {{
      margin-top: 18px;
      font-size: 13px;
      color: var(--muted);
    }}

    @keyframes rise {{
      from {{
        opacity: 0;
        transform: translateY(22px);
      }}
      to {{
        opacity: 1;
        transform: translateY(0);
      }}
    }}

    @media (max-width: 860px) {{
      .hero,
      .card {{
        padding: 24px;
      }}

      .hero-grid,
      .layout {{
        grid-template-columns: 1fr;
      }}

      .timeline-head {{
        flex-direction: column;
        align-items: flex-start;
      }}
    }}

    @media (max-width: 520px) {{
      .container {{
        width: min(100% - 20px, 1080px);
        padding-top: 20px;
      }}

      .hero {{
        padding: 22px;
      }}

      h1 {{
        font-size: 34px;
      }}

      .hero-copy .tagline,
      .summary,
      .project-card p,
      .detail-list {{
        font-size: 15px;
      }}
    }}
  </style>
</head>
<body>
  <main class="container">
    <section class="hero">
      <div class="hero-grid">
        <div class="hero-copy">
          <div class="eyebrow">Resume</div>
          <div>
            <h1>{escape(RESUME["name"])}</h1>
            <p class="title">{escape(RESUME["title"])}</p>
          </div>
          <p class="tagline">{escape(RESUME["tagline"])}</p>
        </div>
        <aside class="hero-card">
          <div class="contact-list">
            <div>
              <span>所在地</span>
              {escape(RESUME["location"])}
            </div>
            <div>
              <span>邮箱</span>
              <a href="mailto:{escape(RESUME["email"])}">{escape(RESUME["email"])}</a>
            </div>
            <div>
              <span>电话</span>
              <a href="tel:{escape(RESUME["phone"])}">{escape(RESUME["phone"])}</a>
            </div>
            <div>
              <span>主页</span>
              <a href="{escape(RESUME["website"])}" target="_blank" rel="noreferrer">{escape(RESUME["website"])}</a>
            </div>
          </div>
        </aside>
      </div>
    </section>

    <section class="layout">
      <div class="stack">
        <article class="card">
          <h2 class="section-title">个人简介</h2>
          <p class="summary">{escape(RESUME["summary"])}</p>
        </article>

        <article class="card">
          <h2 class="section-title">核心技能</h2>
          <div class="skills">{skill_tags}</div>
        </article>

        <article class="card">
          <h2 class="section-title">教育经历</h2>
          <div class="education-line">
            <strong>{escape(education["school"])}</strong>
            <span class="muted">{escape(education["major"])}</span>
            <span class="pill">{escape(education["period"])}</span>
          </div>
        </article>
      </div>

      <div class="stack main">
        <article class="card">
          <h2 class="section-title">工作经历</h2>
          {experience_html}
        </article>

        <article class="card">
          <h2 class="section-title">项目经历</h2>
          {projects_html}
        </article>

        <article class="card">
          <h2 class="section-title">说明</h2>
          <p class="summary">
            这个页面由 Python 标准库直接提供服务，不依赖第三方框架，适合在
            `conda base` 环境里快速启动和修改。
          </p>
          <p class="footer-note">
            修改简历内容时，只需要编辑 `app.py` 里的 `RESUME` 数据。
          </p>
        </article>
      </div>
    </section>
  </main>
</body>
</html>
"""


class ResumeHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Not Found")
            return

        html = build_html().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(html)))
        self.end_headers()
        self.wfile.write(html)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    server = HTTPServer((HOST, PORT), ResumeHandler)
    print(f"Resume site running: http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
