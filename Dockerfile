# استخدام Python 3.11 كصورة أساسية
FROM python:3.11-slim

# تثبيت FFmpeg والأدوات المطلوبة
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    && rm -rf /var/lib/apt/lists/*

# تعيين مجلد العمل
WORKDIR /app

# نسخ ملف المتطلبات
COPY requirements.txt .

# تثبيت المكتبات
RUN pip install --no-cache-dir -r requirements.txt

# نسخ باقي الملفات
COPY . .

# إنشاء مجلد التحميلات
RUN mkdir -p downloads

# تشغيل البوت
CMD ["python", "bot.py"]
