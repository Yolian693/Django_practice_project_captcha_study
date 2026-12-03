from django.shortcuts import render

class UpgradeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # 过滤逻辑：以 /middleware/ 开头就返回维护页面
        if request.path.startswith("/middleware/"):
            return render(request, "upgrade.html")
        response = self.get_response(request)
        return response
