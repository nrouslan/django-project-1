def get_email_data(
    article_title: str,
    article_uri: str,
    sender_name: str,
    sender_comments: str,
) -> tuple[str, str]:
    subject = f"{sender_name} рекомендует вам прочитать {article_title}"
    message = (
        f'Прочитайте статью "{article_title}" по адресу {article_uri}\n'
        f"Комментарии {sender_name} по статье: {sender_comments}"
    )
    return subject, message
