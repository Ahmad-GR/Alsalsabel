# البدء السريع

## تشغيل الخادم

```powershell
cd server
npm install
npm start
```

يفتح التطبيق على:

- http://localhost:5001

## تشغيل تطبيق Flutter

```powershell
cd Alsalsabel_app
flutter pub get
flutter analyze
flutter run
```

## إعدادات البيئة

انسخ `server/.env.example` إلى `server/.env`.

راجع المتغيرات الخاصة بقاعدة البيانات، البريد الإلكتروني، Stripe، Tap، Bunny وCloudinary، ثم أضف المفاتيح الحقيقية فقط على البيئة المحلية أو خادم النشر.

لا تضع مفاتيح حسابات حقيقية داخل المستودع أو ملفات التوثيق.
