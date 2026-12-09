def get_email_info(
    article_title: str, article_uri: str, sender_name: str, sender_comments: str
) -> list[str]:
    email_subject = f"{sender_name} рекомендует вам прочитать {article_title}"
    email_message = (
        f'Прочитайте статью "{article_title}" по адресу {article_uri}\n'
        + f"Комментарии {sender_name} по статье: {sender_comments}"
    )
    return [email_subject, email_message]
