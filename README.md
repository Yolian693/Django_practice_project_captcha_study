# captcha_study

Django 图片验证码学习 Demo | Django Captcha Demo

## 简介 / Introduction

Django 6.1.3 实现图片验证码登录 + URL 过滤中间件练习项目。
A simple learning demo for image captcha login and URL filter middleware with Django 6.1.3.

功能 / Features

- 使用 Pillow 生成验证码图片
- 验证码存入服务端 Session 校验
- 点击图片刷新验证码（防缓存）
- 登录、退出、`@login_required` 鉴权
- 路由命名空间反向解析
- 自定义中间件拦截指定路径，展示维护页面
- Generate captcha via Pillow
- Server-side session validation
- Click to refresh captcha (anti-cache)
- Login, logout and `@login_required`
- URL namespace reverse lookup
- Custom middleware to intercept path and show maintenance page

## 技术栈 / Tech Stack

Python 3.12 | Django 6.1.3 | Pillow | HTML + JS

## 快速启动 / Quick Start

```
git clone <repo-url>
cd captcha_study

python -m venv venv
# Windows: venv\Scripts\activate
pip install django pillow

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

访问 / Visit：

- 登录页：`http://127.0.0.1:8000/login/`
- 维护拦截测试：`http://127.0.0.1:8000/middleware/`

## 项目结构 / Project Structure

```
captcha_study/
├── captcha_study/      # 项目配置 / project config
├── captcha_app/        # 业务应用 / app
│   ├── templates/
│   ├── middlewares.py
│   ├── urls.py
│   └── views.py
└── manage.py
```

## 说明 / Notes

- 默认使用 Windows 黑体 `simhei.ttf`，缺失自动回退默认字体
- 中间件配置在 `settings.py` 的 `MIDDLEWARE` 列表
- 仅学习用途，不适合直接上线
- 验证码在服务端校验
- Default font: `simhei.ttf` on Windows, fallback if unavailable
- Middleware registered in `MIDDLEWARE` in settings.py
- For study only, not production-ready
- Captcha validated on server side

## License

MIT
