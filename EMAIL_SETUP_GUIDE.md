# Email Setup Guide for Contact Form

## Email পাওয়ার জন্য Gmail App Password Setup করুন

### Step 1: Gmail Account Settings
1. আপনার Gmail account এ যান (ratanmajhi1203@gmail.com)
2. Google Account settings এ যান: https://myaccount.google.com/

### Step 2: Enable 2-Step Verification (যদি এখনো না করে থাকেন)
1. "Security" section এ যান
2. "2-Step Verification" খুঁজুন এবং enable করুন
3. আপনার phone number দিয়ে verify করুন

### Step 3: Create App Password
1. Security section এ "App passwords" খুঁজুন
   - Link: https://myaccount.google.com/apppasswords
2. "Select app" dropdown থেকে "Mail" select করুন
3. "Select device" dropdown থেকে "Other (Custom name)" select করুন
4. Name দিন: "Portfolio Contact Form"
5. "Generate" button এ click করুন
6. একটি 16-character password দেখাবে (যেমন: "abcd efgh ijkl mnop")
7. এই password copy করুন

### Step 4: Update .env File
1. `backend\.env` file open করুন
2. `EMAIL_HOST_PASSWORD` এর value তে generated app password paste করুন:
   ```
   EMAIL_HOST_PASSWORD=abcdefghijklmnop
   ```
   (Note: spaces remove করে দিন)

### Step 5: Restart Django Server
1. Django development server restart করুন:
   ```bash
   cd backend
   .\venv\Scripts\activate
   python manage.py runserver
   ```

## Testing Email

1. আপনার website এর contact form fill করুন
2. Submit করুন
3. আপনার email (ratanmajhi1203@gmail.com) check করুন
4. একটি notification email পাবেন নতুন message সহ

## Troubleshooting

### যদি email না আসে:
1. `.env` file এ সঠিক app password আছে কিনা check করুন
2. Django server terminal এ error message check করুন
3. Gmail এ "Less secure app access" enable আছে কিনা check করুন (though App Password recommended)
4. Spam folder check করুন

### Alternative: Console Backend (Testing জন্য)
যদি Gmail setup করতে সমস্যা হয়, testing এর জন্য console backend use করতে পারেন:

`.env` file এ change করুন:
```
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

এতে email terminal console এ print হবে (actual email পাঠাবে না)।

## Important Notes

- ⚠️ **App Password কখনো share করবেন না**
- ⚠️ **GitHub এ `.env` file push করবেন না** (already `.gitignore` এ আছে)
- Production এ আরো secure email service (like SendGrid, AWS SES) use করার পরামর্শ দেওয়া হয়

## Current Configuration

- **From Email**: ratanmajhi1203@gmail.com
- **Admin Email**: ratanmajhi1203@gmail.com
- **SMTP Host**: smtp.gmail.com
- **Port**: 587
- **TLS**: Enabled

যখন কেউ contact form submit করবে, আপনি ratanmajhi1203@gmail.com এ একটি notification email পাবেন।
