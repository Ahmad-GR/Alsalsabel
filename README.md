# السلسبيل

منصة تعليمية لتعلم القرآن الكريم والسنة النبوية الشريفة، مخصصة للطلاب والمعلمين والمديرين.

## التشغيل

```powershell
cd server
npm install
npm start
```

يفتح الموقع افتراضيًا على:

- http://localhost:5001

## التطبيق

مشروع Flutter موجود داخل مجلد `Alsalsabel_app`.

```powershell
cd Alsalsabel_app
flutter pub get
flutter analyze
flutter run
```

## الإعدادات

انسخ `server/.env.example` إلى `server/.env` واضبط مفاتيح قاعدة البيانات والبريد والدفع والخدمات الخارجية.

لا تحفظ مفاتيح حقيقية داخل ملفات التوثيق أو المستودع.
