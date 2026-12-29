Last updated: 2026-12-06

# مكتبة mailsuite للغة APL

مكتبة mailsuite للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mailsuite`.

## التثبيت

```
عمار مكتبة تحميل mailsuite
```

أو من داخل مشروعك:

```apl
استورد mailsuite
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mailsuite`، فلازم تكون متسطبة:

```
pip install mailsuite
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 86، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميلسويت_ارك_ARC_خطأ` | `mailsuite.arc.ARCError` | دالة |
| `ميلسويت_ارك_سيل_يميل` | `mailsuite.arc.seal_email` | دالة |
| `ميلسويت_ارك_فيريفي_ارك_سلسلة` | `mailsuite.arc.verify_arc_chain` | دالة |
| `ميلسويت_دكيم_DKIM_خطأ` | `mailsuite.dkim.DKIMError` | دالة |
| `ميلسويت_دكيم_جلب_دكيم_بوبليك_مفتاح` | `mailsuite.dkim.get_dkim_public_key` | دالة |
| `ميلسويت_دكيم_جينيرات_دكيم_بريفات_مفتاح` | `mailsuite.dkim.generate_dkim_private_key` | دالة |
| `ميلسويت_دكيم_جينيرات_دكيم_تكست_ريكورد` | `mailsuite.dkim.generate_dkim_txt_record` | دالة |
| `ميلسويت_دكيم_جينيرات_دكيم_كيبير` | `mailsuite.dkim.generate_dkim_keypair` | دالة |
| `ميلسويت_دكيم_سيجن_يميل` | `mailsuite.dkim.sign_email` | دالة |
| `ميلسويت_دكيم_فيريفي_يميل` | `mailsuite.dkim.verify_email` | دالة |
| `ميلسويت_سمتب_SMTP_خطأ` | `mailsuite.smtp.SMTPError` | دالة |
| `ميلسويت_سمتب_سيند_يميل` | `mailsuite.smtp.send_email` | دالة |
| `ميلسويت_ميلبوكس_أساس_فولدير_نوت_فاوند_خطأ` | `mailsuite.mailbox.base.FolderNotFoundError` | دالة |
| `ميلسويت_ميلبوكس_أساس_فولدير_يكسيستس_خطأ` | `mailsuite.mailbox.base.FolderExistsError` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون` | `mailsuite.mailbox.base.MailboxConnection` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_إنشاء_فولدير` | `mailsuite.mailbox.base.MailboxConnection.create_folder` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_احذف_فولدير` | `mailsuite.mailbox.base.MailboxConnection.delete_folder` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_احذف_ميساج` | `mailsuite.mailbox.base.MailboxConnection.delete_message` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_رينام_فولدير` | `mailsuite.mailbox.base.MailboxConnection.rename_folder` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_سيند_ميساج` | `mailsuite.mailbox.base.MailboxConnection.send_message` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_فولدير_يكسيستس` | `mailsuite.mailbox.base.MailboxConnection.folder_exists` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_فيتش_ميساج` | `mailsuite.mailbox.base.MailboxConnection.fetch_message` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_فيتش_ميساجيس` | `mailsuite.mailbox.base.MailboxConnection.fetch_messages` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_كيباليف` | `mailsuite.mailbox.base.MailboxConnection.keepalive` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_موف_فولدير` | `mailsuite.mailbox.base.MailboxConnection.move_folder` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_موف_ميساج` | `mailsuite.mailbox.base.MailboxConnection.move_message` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_ميرج_فولديرس` | `mailsuite.mailbox.base.MailboxConnection.merge_folders` | دالة |
| `ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_واتش` | `mailsuite.mailbox.base.MailboxConnection.watch` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون` | `mailsuite.mailbox.gmail.GmailConnection` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_إنشاء_فولدير` | `mailsuite.mailbox.gmail.GmailConnection.create_folder` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_احذف_فولدير` | `mailsuite.mailbox.gmail.GmailConnection.delete_folder` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_احذف_ميساج` | `mailsuite.mailbox.gmail.GmailConnection.delete_message` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_رينام_فولدير` | `mailsuite.mailbox.gmail.GmailConnection.rename_folder` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_سيند_ميساج` | `mailsuite.mailbox.gmail.GmailConnection.send_message` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_فولدير_يكسيستس` | `mailsuite.mailbox.gmail.GmailConnection.folder_exists` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_فيتش_ميساج` | `mailsuite.mailbox.gmail.GmailConnection.fetch_message` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_فيتش_ميساجيس` | `mailsuite.mailbox.gmail.GmailConnection.fetch_messages` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_كيباليف` | `mailsuite.mailbox.gmail.GmailConnection.keepalive` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_موف_ميساج` | `mailsuite.mailbox.gmail.GmailConnection.move_message` | دالة |
| `ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_واتش` | `mailsuite.mailbox.gmail.GmailConnection.watch` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون` | `mailsuite.mailbox.maildir.MaildirConnection` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_إنشاء_فولدير` | `mailsuite.mailbox.maildir.MaildirConnection.create_folder` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_احذف_فولدير` | `mailsuite.mailbox.maildir.MaildirConnection.delete_folder` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_احذف_ميساج` | `mailsuite.mailbox.maildir.MaildirConnection.delete_message` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_رينام_فولدير` | `mailsuite.mailbox.maildir.MaildirConnection.rename_folder` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_سيند_ميساج` | `mailsuite.mailbox.maildir.MaildirConnection.send_message` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_فولدير_يكسيستس` | `mailsuite.mailbox.maildir.MaildirConnection.folder_exists` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_فيتش_ميساج` | `mailsuite.mailbox.maildir.MaildirConnection.fetch_message` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_فيتش_ميساجيس` | `mailsuite.mailbox.maildir.MaildirConnection.fetch_messages` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_كيباليف` | `mailsuite.mailbox.maildir.MaildirConnection.keepalive` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_موف_ميساج` | `mailsuite.mailbox.maildir.MaildirConnection.move_message` | دالة |
| `ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_واتش` | `mailsuite.mailbox.maildir.MaildirConnection.watch` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون` | `mailsuite.mailbox.imap.IMAPConnection` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_إنشاء_فولدير` | `mailsuite.mailbox.imap.IMAPConnection.create_folder` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_احذف_فولدير` | `mailsuite.mailbox.imap.IMAPConnection.delete_folder` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_احذف_ميساج` | `mailsuite.mailbox.imap.IMAPConnection.delete_message` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_رينام_فولدير` | `mailsuite.mailbox.imap.IMAPConnection.rename_folder` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_سيند_ميساج` | `mailsuite.mailbox.imap.IMAPConnection.send_message` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_فولدير_يكسيستس` | `mailsuite.mailbox.imap.IMAPConnection.folder_exists` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_فيتش_ميساج` | `mailsuite.mailbox.imap.IMAPConnection.fetch_message` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_فيتش_ميساجيس` | `mailsuite.mailbox.imap.IMAPConnection.fetch_messages` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_كيباليف` | `mailsuite.mailbox.imap.IMAPConnection.keepalive` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_موف_ميساج` | `mailsuite.mailbox.imap.IMAPConnection.move_message` | دالة |
| `ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_واتش` | `mailsuite.mailbox.imap.IMAPConnection.watch` | دالة |
| `ميلسويت_وتيلس_إنشاء_يميل` | `mailsuite.utils.create_email` | دالة |
| `ميلسويت_وتيلس_بارس_اوثينتيكاتيون_ريسولتس` | `mailsuite.utils.parse_authentication_results` | دالة |
| `ميلسويت_وتيلس_بارس_دكيم_سيجناتور` | `mailsuite.utils.parse_dkim_signature` | دالة |
| `ميلسويت_وتيلس_بارس_يميل` | `mailsuite.utils.parse_email` | دالة |
| `ميلسويت_وتيلس_بارس_يميل_ادريس` | `mailsuite.utils.parse_email_address` | دالة |
| `ميلسويت_وتيلس_تشيك_ميساج_ليميتس` | `mailsuite.utils.check_message_limits` | دالة |
| `ميلسويت_وتيلس_جلب_اعكس_دنس` | `mailsuite.utils.get_reverse_dns` | دالة |
| `ميلسويت_وتيلس_جلب_فيلينام_ساف_نص` | `mailsuite.utils.get_filename_safe_string` | دالة |
| `ميلسويت_وتيلس_ديكود_أساس_64` | `mailsuite.utils.decode_base64` | دالة |
| `ميلسويت_وتيلس_فروم_تروستيد_دومين` | `mailsuite.utils.from_trusted_domain` | دالة |
| `ميلسويت_وتيلس_كونفيرت_اوتلوك_مسج` | `mailsuite.utils.convert_outlook_msg` | دالة |
| `ميلسويت_وتيلس_كويري_دنس` | `mailsuite.utils.query_dns` | دالة |
| `ميلسويت_وتيلس_ميساج_حد_يكسيديد` | `mailsuite.utils.MessageLimitExceeded` | دالة |
| `ميلسويت_وتيلس_هل_اوتلوك_مسج` | `mailsuite.utils.is_outlook_msg` | دالة |
| `ميلسويت_وتيلس_يميل_بارسير_خطأ` | `mailsuite.utils.EmailParserError` | دالة |
| `ميلسويت_يماب_IMAP_كلينت` | `mailsuite.imap.IMAPClient` | دالة |
| `ميلسويت_يماب_IMAP_كلينت_إنشاء_فولدير` | `mailsuite.imap.IMAPClient.create_folder` | دالة |
| `ميلسويت_يماب_IMAP_كلينت_احذف_ميساجيس` | `mailsuite.imap.IMAPClient.delete_messages` | دالة |
| `ميلسويت_يماب_IMAP_كلينت_ريسيت_كونيكتيون` | `mailsuite.imap.IMAPClient.reset_connection` | دالة |
| `ميلسويت_يماب_IMAP_كلينت_فيتش_ميساج` | `mailsuite.imap.IMAPClient.fetch_message` | دالة |
| `ميلسويت_يماب_IMAP_كلينت_موف_ميساجيس` | `mailsuite.imap.IMAPClient.move_messages` | دالة |
| `ميلسويت_يماب_أقصى_ريتريس_يكسيديد` | `mailsuite.imap.MaxRetriesExceeded` | دالة |
| `ميلسويت_سمتب_CERT_NONE` | `mailsuite.smtp.CERT_NONE` | ثابت |
| `ميلسويت_ميلبوكس_TYPE_تشيكينج` | `mailsuite.mailbox.TYPE_CHECKING` | ثابت |
| `ميلسويت_وتيلس_MAX_MIME_PARTS` | `mailsuite.utils.MAX_MIME_PARTS` | ثابت |
| `ميلسويت_وتيلس_MAX_PART_DEPTH` | `mailsuite.utils.MAX_PART_DEPTH` | ثابت |
| `ميلسويت_وتيلس_MAX_ادريس_هيدير_CHARS` | `mailsuite.utils.MAX_ADDRESS_HEADER_CHARS` | ثابت |
| `ميلسويت_وتيلس_MAX_باونداري_TESTS` | `mailsuite.utils.MAX_BOUNDARY_TESTS` | ثابت |
| `ميلسويت_وتيلس_MAX_هيدير_FIELD_طول` | `mailsuite.utils.MAX_HEADER_FIELD_LENGTH` | ثابت |
| `ميلسويت_وتيلس_MAX_هيدير_LINES` | `mailsuite.utils.MAX_HEADER_LINES` | ثابت |
| `ميلسويت_يماب_CERT_NONE` | `mailsuite.imap.CERT_NONE` | ثابت |
