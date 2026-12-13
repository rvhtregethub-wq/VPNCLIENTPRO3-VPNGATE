رفع مشکل آپدیت نشدن سرورها

این سه فایل را در ریشه مخزن VPNCLIENTPRO3-VPNGATE قرار بده:
- index.html (نسخه اصلاح‌شده)
- update_servers.py
- پوشه .github/workflows/update-servers.yml

سپس در GitHub وارد Actions شو، گردش‌کار Update VPN Gate servers را انتخاب کن و Run workflow را بزن.
بار اول فایل servers.json توسط اکشن ساخته می‌شود. بعد از آن هر ۳۰ دقیقه یک‌بار به‌روزرسانی اجرا می‌شود.

در Settings > Pages مطمئن شو Pages از شاخه main و پوشه / (root) منتشر می‌شود.
اگر workflow خطا داد، از صفحه Actions تصویر خطا را بفرست.
