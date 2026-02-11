"""
ملف الإعدادات - Configuration File
"""

import os

# ════════════════════════════════════════════════════════════
#                    معلومات API تليجرام
# ════════════════════════════════════════════════════════════

# احصل عليها من: https://my.telegram.org
API_ID = int(os.getenv("API_ID", "12345678"))
API_HASH = os.getenv("API_HASH", "your_api_hash_here")

# توكن البوت من @BotFather
BOT_TOKEN = os.getenv("BOT_TOKEN", "your_bot_token_here")

# Session String للحساب المساعد (سيتم إنشاؤه)
SESSION_STRING = os.getenv("SESSION_STRING", "your_session_string_here")


# ════════════════════════════════════════════════════════════
#                    إعدادات قاعدة البيانات
# ════════════════════════════════════════════════════════════

# استخدام PostgreSQL من Railway أو قاعدة بيانات خارجية
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///radio_bot.db")

# إذا كان الرابط يبدأ بـ postgres:// نغيره لـ postgresql://
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)


# ════════════════════════════════════════════════════════════
#                    إعدادات الراديو
# ════════════════════════════════════════════════════════════

# مجلد حفظ الأغاني
DOWNLOAD_FOLDER = os.getenv("DOWNLOAD_FOLDER", "downloads")

# الحد الأقصى لحجم الملف (بالميجابايت)
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", "200"))

# جودة الصوت
AUDIO_QUALITY = os.getenv("AUDIO_QUALITY", "192")  # kbps

# التشغيل التلقائي (افتراضي)
DEFAULT_AUTOPLAY = os.getenv("DEFAULT_AUTOPLAY", "true").lower() == "true"

# الحد الأقصى للأغاني في القائمة
MAX_PLAYLIST_SIZE = int(os.getenv("MAX_PLAYLIST_SIZE", "1000"))


# ════════════════════════════════════════════════════════════
#                    إعدادات المشرفين
# ════════════════════════════════════════════════════════════

# معرفات المطورين (Telegram User IDs)
SUDO_USERS_STR = os.getenv("SUDO_USERS", "123456789")
SUDO_USERS = [int(x.strip()) for x in SUDO_USERS_STR.split(",") if x.strip().isdigit()]


# ════════════════════════════════════════════════════════════
#                    رسائل النظام
# ════════════════════════════════════════════════════════════

MESSAGES = {
    "no_permission": "⚠️ ليس لديك صلاحية لتنفيذ هذا الأمر!",
    "no_songs": "📋 لا توجد أغاني في قائمة التشغيل!",
    "already_playing": "▶️ الراديو يعمل بالفعل!",
    "not_playing": "⏹️ الراديو متوقف حالياً!",
    "song_added": "✅ تمت إضافة الأغنية بنجاح!",
    "download_error": "❌ حدث خطأ أثناء التحميل!",
    "invalid_url": "❌ رابط غير صحيح!",
    "file_too_large": "❌ الملف كبير جداً! الحد الأقصى: {}MB",
}
