import random
from io import BytesIO
import string
from django.shortcuts import render, redirect
from django.http import HttpResponse
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from django.contrib import auth
from django.contrib.auth.decorators import login_required


def random_str(length=4):
    return ''.join(random.sample(string.ascii_letters, length))


def random_color():
    return random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)


def generate_captcha(width=160, height=40, length=4):
    image = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(image)
    code = random_str(length)

    # 干扰线替代密集噪点
    for _ in range(5):
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = random.randint(0, width)
        y2 = random.randint(0, height)
        draw.line((x1, y1, x2, y2), fill=random_color())

    try:
        font_path = r"C:\Windows\Fonts\simhei.ttf"
        font = ImageFont.truetype(font_path, size=30)
    except:
        font = ImageFont.load_default(size=30)

    for t in range(length):
        draw.text((40 * t + 5, 5), code[t], font=font, fill=random_color())

    image = image.filter(ImageFilter.BLUR)
    return image, code


def captcha_img(request):
    img, code = generate_captcha()
    request.session['code'] = code  # 存的 key：code
    stream = BytesIO()
    img.save(stream, 'png')
    return HttpResponse(stream.getvalue(), content_type="image/png")


def login(request):
    if request.method == 'GET':
        error = request.session.get('error', '')
        request.session['error'] = ''
        return render(request, 'login.html', {'error': error})
    else:
        # 和表单 name 对齐：username、password、captcha
        username = request.POST.get('username')
        password = request.POST.get('password')
        input_captcha = request.POST.get('captcha', '').strip()
        session_code = request.session.get('code', '').strip()

        # 先校验验证码（忽略大小写）
        if input_captcha.lower() != session_code.lower():
            request.session['error'] = "验证码错误"
            return redirect('captcha_app:login')

        # 验证码通过再校验账号密码
        user = auth.authenticate(username=username, password=password)
        if user:
            auth.login(request, user)
            return redirect('captcha_app:index')
        else:
            request.session['error'] = "用户名或密码错误"
            return redirect('captcha_app:login')


def logout(request):
    auth.logout(request)
    return redirect('captcha_app:login')


@login_required(login_url='captcha_app:login')
def index(request):
    return render(request, 'index.html')


if __name__ == '__main__':
    img, code = generate_captcha()
    img.save('code.png')
    print(code)
