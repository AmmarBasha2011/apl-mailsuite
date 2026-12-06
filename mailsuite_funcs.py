"""مولّد تلقائياً — مكتبة mailsuite لـ APL.

مكتبة mailsuite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mailsuite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAILSUITE_FUNCS = {
    "ميلسويت_ارك_ARC_خطأ": "mailsuite.arc.ARCError",
    "ميلسويت_ارك_سيل_يميل": "mailsuite.arc.seal_email",
    "ميلسويت_ارك_فيريفي_ارك_سلسلة": "mailsuite.arc.verify_arc_chain",
    "ميلسويت_دكيم_DKIM_خطأ": "mailsuite.dkim.DKIMError",
    "ميلسويت_دكيم_جلب_دكيم_بوبليك_مفتاح": "mailsuite.dkim.get_dkim_public_key",
    "ميلسويت_دكيم_جينيرات_دكيم_بريفات_مفتاح": "mailsuite.dkim.generate_dkim_private_key",
    "ميلسويت_دكيم_جينيرات_دكيم_تكست_ريكورد": "mailsuite.dkim.generate_dkim_txt_record",
    "ميلسويت_دكيم_جينيرات_دكيم_كيبير": "mailsuite.dkim.generate_dkim_keypair",
    "ميلسويت_دكيم_سيجن_يميل": "mailsuite.dkim.sign_email",
    "ميلسويت_دكيم_فيريفي_يميل": "mailsuite.dkim.verify_email",
    "ميلسويت_سمتب_SMTP_خطأ": "mailsuite.smtp.SMTPError",
    "ميلسويت_سمتب_سيند_يميل": "mailsuite.smtp.send_email",
    "ميلسويت_ميلبوكس_أساس_فولدير_نوت_فاوند_خطأ": "mailsuite.mailbox.base.FolderNotFoundError",
    "ميلسويت_ميلبوكس_أساس_فولدير_يكسيستس_خطأ": "mailsuite.mailbox.base.FolderExistsError",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون": "mailsuite.mailbox.base.MailboxConnection",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_إنشاء_فولدير": "mailsuite.mailbox.base.MailboxConnection.create_folder",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_احذف_فولدير": "mailsuite.mailbox.base.MailboxConnection.delete_folder",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_احذف_ميساج": "mailsuite.mailbox.base.MailboxConnection.delete_message",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_رينام_فولدير": "mailsuite.mailbox.base.MailboxConnection.rename_folder",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_سيند_ميساج": "mailsuite.mailbox.base.MailboxConnection.send_message",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_فولدير_يكسيستس": "mailsuite.mailbox.base.MailboxConnection.folder_exists",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_فيتش_ميساج": "mailsuite.mailbox.base.MailboxConnection.fetch_message",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_فيتش_ميساجيس": "mailsuite.mailbox.base.MailboxConnection.fetch_messages",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_كيباليف": "mailsuite.mailbox.base.MailboxConnection.keepalive",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_موف_فولدير": "mailsuite.mailbox.base.MailboxConnection.move_folder",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_موف_ميساج": "mailsuite.mailbox.base.MailboxConnection.move_message",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_ميرج_فولديرس": "mailsuite.mailbox.base.MailboxConnection.merge_folders",
    "ميلسويت_ميلبوكس_أساس_ميلبوكس_كونيكتيون_واتش": "mailsuite.mailbox.base.MailboxConnection.watch",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون": "mailsuite.mailbox.gmail.GmailConnection",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_إنشاء_فولدير": "mailsuite.mailbox.gmail.GmailConnection.create_folder",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_احذف_فولدير": "mailsuite.mailbox.gmail.GmailConnection.delete_folder",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_احذف_ميساج": "mailsuite.mailbox.gmail.GmailConnection.delete_message",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_رينام_فولدير": "mailsuite.mailbox.gmail.GmailConnection.rename_folder",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_سيند_ميساج": "mailsuite.mailbox.gmail.GmailConnection.send_message",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_فولدير_يكسيستس": "mailsuite.mailbox.gmail.GmailConnection.folder_exists",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_فيتش_ميساج": "mailsuite.mailbox.gmail.GmailConnection.fetch_message",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_فيتش_ميساجيس": "mailsuite.mailbox.gmail.GmailConnection.fetch_messages",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_كيباليف": "mailsuite.mailbox.gmail.GmailConnection.keepalive",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_موف_ميساج": "mailsuite.mailbox.gmail.GmailConnection.move_message",
    "ميلسويت_ميلبوكس_جميل_جميل_كونيكتيون_واتش": "mailsuite.mailbox.gmail.GmailConnection.watch",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون": "mailsuite.mailbox.maildir.MaildirConnection",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_إنشاء_فولدير": "mailsuite.mailbox.maildir.MaildirConnection.create_folder",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_احذف_فولدير": "mailsuite.mailbox.maildir.MaildirConnection.delete_folder",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_احذف_ميساج": "mailsuite.mailbox.maildir.MaildirConnection.delete_message",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_رينام_فولدير": "mailsuite.mailbox.maildir.MaildirConnection.rename_folder",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_سيند_ميساج": "mailsuite.mailbox.maildir.MaildirConnection.send_message",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_فولدير_يكسيستس": "mailsuite.mailbox.maildir.MaildirConnection.folder_exists",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_فيتش_ميساج": "mailsuite.mailbox.maildir.MaildirConnection.fetch_message",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_فيتش_ميساجيس": "mailsuite.mailbox.maildir.MaildirConnection.fetch_messages",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_كيباليف": "mailsuite.mailbox.maildir.MaildirConnection.keepalive",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_موف_ميساج": "mailsuite.mailbox.maildir.MaildirConnection.move_message",
    "ميلسويت_ميلبوكس_ميلدير_ميلدير_كونيكتيون_واتش": "mailsuite.mailbox.maildir.MaildirConnection.watch",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون": "mailsuite.mailbox.imap.IMAPConnection",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_إنشاء_فولدير": "mailsuite.mailbox.imap.IMAPConnection.create_folder",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_احذف_فولدير": "mailsuite.mailbox.imap.IMAPConnection.delete_folder",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_احذف_ميساج": "mailsuite.mailbox.imap.IMAPConnection.delete_message",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_رينام_فولدير": "mailsuite.mailbox.imap.IMAPConnection.rename_folder",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_سيند_ميساج": "mailsuite.mailbox.imap.IMAPConnection.send_message",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_فولدير_يكسيستس": "mailsuite.mailbox.imap.IMAPConnection.folder_exists",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_فيتش_ميساج": "mailsuite.mailbox.imap.IMAPConnection.fetch_message",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_فيتش_ميساجيس": "mailsuite.mailbox.imap.IMAPConnection.fetch_messages",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_كيباليف": "mailsuite.mailbox.imap.IMAPConnection.keepalive",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_موف_ميساج": "mailsuite.mailbox.imap.IMAPConnection.move_message",
    "ميلسويت_ميلبوكس_يماب_IMAP_كونيكتيون_واتش": "mailsuite.mailbox.imap.IMAPConnection.watch",
    "ميلسويت_وتيلس_إنشاء_يميل": "mailsuite.utils.create_email",
    "ميلسويت_وتيلس_بارس_اوثينتيكاتيون_ريسولتس": "mailsuite.utils.parse_authentication_results",
    "ميلسويت_وتيلس_بارس_دكيم_سيجناتور": "mailsuite.utils.parse_dkim_signature",
    "ميلسويت_وتيلس_بارس_يميل": "mailsuite.utils.parse_email",
    "ميلسويت_وتيلس_بارس_يميل_ادريس": "mailsuite.utils.parse_email_address",
    "ميلسويت_وتيلس_تشيك_ميساج_ليميتس": "mailsuite.utils.check_message_limits",
    "ميلسويت_وتيلس_جلب_اعكس_دنس": "mailsuite.utils.get_reverse_dns",
    "ميلسويت_وتيلس_جلب_فيلينام_ساف_نص": "mailsuite.utils.get_filename_safe_string",
    "ميلسويت_وتيلس_ديكود_أساس_64": "mailsuite.utils.decode_base64",
    "ميلسويت_وتيلس_فروم_تروستيد_دومين": "mailsuite.utils.from_trusted_domain",
    "ميلسويت_وتيلس_كونفيرت_اوتلوك_مسج": "mailsuite.utils.convert_outlook_msg",
    "ميلسويت_وتيلس_كويري_دنس": "mailsuite.utils.query_dns",
    "ميلسويت_وتيلس_ميساج_حد_يكسيديد": "mailsuite.utils.MessageLimitExceeded",
    "ميلسويت_وتيلس_هل_اوتلوك_مسج": "mailsuite.utils.is_outlook_msg",
    "ميلسويت_وتيلس_يميل_بارسير_خطأ": "mailsuite.utils.EmailParserError",
    "ميلسويت_يماب_IMAP_كلينت": "mailsuite.imap.IMAPClient",
    "ميلسويت_يماب_IMAP_كلينت_إنشاء_فولدير": "mailsuite.imap.IMAPClient.create_folder",
    "ميلسويت_يماب_IMAP_كلينت_احذف_ميساجيس": "mailsuite.imap.IMAPClient.delete_messages",
    "ميلسويت_يماب_IMAP_كلينت_ريسيت_كونيكتيون": "mailsuite.imap.IMAPClient.reset_connection",
    "ميلسويت_يماب_IMAP_كلينت_فيتش_ميساج": "mailsuite.imap.IMAPClient.fetch_message",
    "ميلسويت_يماب_IMAP_كلينت_موف_ميساجيس": "mailsuite.imap.IMAPClient.move_messages",
    "ميلسويت_يماب_أقصى_ريتريس_يكسيديد": "mailsuite.imap.MaxRetriesExceeded",
}

MAILSUITE_CONSTS = {
    "ميلسويت_سمتب_CERT_NONE": "mailsuite.smtp.CERT_NONE",
    "ميلسويت_ميلبوكس_TYPE_تشيكينج": "mailsuite.mailbox.TYPE_CHECKING",
    "ميلسويت_وتيلس_MAX_MIME_PARTS": "mailsuite.utils.MAX_MIME_PARTS",
    "ميلسويت_وتيلس_MAX_PART_DEPTH": "mailsuite.utils.MAX_PART_DEPTH",
    "ميلسويت_وتيلس_MAX_ادريس_هيدير_CHARS": "mailsuite.utils.MAX_ADDRESS_HEADER_CHARS",
    "ميلسويت_وتيلس_MAX_باونداري_TESTS": "mailsuite.utils.MAX_BOUNDARY_TESTS",
    "ميلسويت_وتيلس_MAX_هيدير_FIELD_طول": "mailsuite.utils.MAX_HEADER_FIELD_LENGTH",
    "ميلسويت_وتيلس_MAX_هيدير_LINES": "mailsuite.utils.MAX_HEADER_LINES",
    "ميلسويت_يماب_CERT_NONE": "mailsuite.imap.CERT_NONE",
}

IMPORT_MODULES = ['mailsuite', 'mailsuite.arc', 'mailsuite.dkim', 'mailsuite.imap', 'mailsuite.mailbox', 'mailsuite.mailbox.base', 'mailsuite.mailbox.gmail', 'mailsuite.mailbox.imap', 'mailsuite.mailbox.maildir', 'mailsuite.smtp', 'mailsuite.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mailsuite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAILSUITE_HELP = [
    "# mailsuite - مكتبة mailsuite للغة APL",
]

_MAILSUITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mailsuite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAILSUITE_CONSTS:
        return MAILSUITE_CONSTS[word]
    if word in MAILSUITE_FUNCS:
        return MAILSUITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAILSUITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAILSUITE_TOKEN.sub(_mailsuite_replace, text)
